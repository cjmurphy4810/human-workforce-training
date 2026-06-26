#!/usr/bin/env python3
"""Converts HumanWorkforceVault episode summaries into learn/data JSON files.
Run from any directory: python learn/scripts/build_data.py
"""
import re, json, sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
VAULT_DIR  = SCRIPT_DIR.parent.parent.parent / "HumanWorkforceVault"
OUT_DIR    = SCRIPT_DIR.parent / "data"
SUMMARIES_DIR = VAULT_DIR / "youtube" / "summaries"
MASTER_INDEX  = VAULT_DIR / "topic-index" / "master-index.md"

STOP_WORDS = {
    'and','the','of','in','a','an','to','for','is','are','that',
    'this','with','from','by','as','at','over','when','how','why',
    'what','who','not','but','than','into','its','their','our','your',
}


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r'[&/]', '-', text)
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s-]+', '-', text).strip('-')
    return text


def _extract(pattern, text):
    m = re.search(pattern, text)
    return m.group(1).strip() if m else None


def parse_episode_text(text: str) -> dict:
    """Parse a single episode summary markdown string into a dict."""
    video_id = _extract(r'\*\*Video ID:\*\*\s*(\S+)', text)
    url      = _extract(r'\*\*URL:\*\*\s*(https://\S+)', text)
    ep_num   = _extract(r'\*\*Episode:\*\*\s*(\d+)', text)
    if not (video_id and url and ep_num):
        return None

    # Title from "# Summary: ..." heading
    title_m = re.search(r'^# Summary:\s*(.+)$', text, re.MULTILINE)
    title = title_m.group(1).strip() if title_m else ''

    # Executive Summary section
    summary_m = re.search(r'# Executive Summary\s*\n+([\s\S]+?)(?=\n#\s|\Z)', text)
    summary = summary_m.group(1).strip()[:500] if summary_m else ''

    # Key Themes — bold label before em dash or end
    themes = []
    themes_m = re.search(r'# Key Themes\s*\n+([\s\S]+?)(?=\n#\s|\Z)', text)
    if themes_m:
        for line in themes_m.group(1).split('\n'):
            line = line.strip()
            if not line.startswith('-'):
                continue
            bold_m = re.match(r'-\s+\*\*(.+?)\*\*', line)
            if bold_m:
                themes.append(bold_m.group(1).strip())
            else:
                plain = line.lstrip('- ').strip()
                if plain:
                    themes.append(plain[:80])

    # Relevance sections
    relevance = {}
    for key, pattern in [
        ('ai',               r'\*\*AI:\*\*\s*([\s\S]+?)(?=\n\*\*|\Z)'),
        ('workforce',        r'\*\*Workforce:\*\*\s*([\s\S]+?)(?=\n\*\*|\Z)'),
        ('leadership',       r'\*\*Leadership:\*\*\s*([\s\S]+?)(?=\n\*\*|\Z)'),
        ('risk',             r'\*\*Risk[^*]*\*\*:?\s*([\s\S]+?)(?=\n\*\*|\Z)'),
        ('businessContinuity', r'\*\*Business Continuity:\*\*\s*([\s\S]+?)(?=\n\*\*|\Z)'),
    ]:
        m = re.search(pattern, text)
        relevance[key] = m.group(1).strip()[:300] if m else ''

    # Keywords: tokenise themes, filter stop words
    all_words = []
    for theme in themes:
        words = re.split(r'[\s\-,.:;!?()/]+', theme.lower())
        all_words.extend(w for w in words if w and w not in STOP_WORDS and len(w) > 3)
    seen = set()
    keywords = []
    for w in all_words:
        if w not in seen:
            seen.add(w)
            keywords.append(w)
    keywords = keywords[:15]

    # Clean up URL (sometimes has trailing punctuation from markdown)
    url = url.rstrip(').,')

    return {
        'id':         ep_num.zfill(3),
        'title':      title,
        'youtubeUrl': url,
        'videoId':    video_id,
        'summary':    summary,
        'topics':     [],
        'themes':     themes,
        'relevance':  relevance,
        'keywords':   keywords,
    }


def parse_master_index_text(text: str) -> list:
    """Parse master-index markdown into list of topic dicts."""
    topics = []
    current = None
    for line in text.split('\n'):
        h3 = re.match(r'^### (.+)$', line)
        if h3:
            current = {
                'id':         slugify(h3.group(1).strip()),
                'name':       h3.group(1).strip(),
                'description': '',
                'episodeIds': [],
            }
            topics.append(current)
            continue
        if current:
            ep_m = re.search(r'— Episode (\d+)', line)
            if ep_m:
                current['episodeIds'].append(ep_m.group(1).zfill(3))
    return topics


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    if not SUMMARIES_DIR.exists():
        print(f"ERROR: vault not found at {VAULT_DIR}", file=sys.stderr)
        sys.exit(1)

    # Parse episodes
    episodes_by_id = {}
    skipped = 0
    for f in sorted(SUMMARIES_DIR.glob('episode-*.md')):
        ep = parse_episode_text(f.read_text(encoding='utf-8'))
        if ep is None:
            skipped += 1
            continue
        episodes_by_id[ep['id']] = ep

    # Parse master index and tag topics onto episodes
    topics = []
    if MASTER_INDEX.exists():
        topics = parse_master_index_text(MASTER_INDEX.read_text(encoding='utf-8'))
        for topic in topics:
            for ep_id in topic['episodeIds']:
                if ep_id in episodes_by_id:
                    ep = episodes_by_id[ep_id]
                    if topic['name'] not in ep['topics']:
                        ep['topics'].append(topic['name'])

    episodes = sorted(episodes_by_id.values(), key=lambda e: e['id'])

    ep_path = OUT_DIR / 'episodes.json'
    ep_path.write_text(json.dumps(episodes, indent=2, ensure_ascii=False))

    topic_path = OUT_DIR / 'topics.json'
    topic_path.write_text(json.dumps(topics, indent=2, ensure_ascii=False))

    print(f"✓ {len(episodes)} episodes → {ep_path}")
    print(f"✓ {len(topics)} topics   → {topic_path}")
    if skipped:
        print(f"  (skipped {skipped} files missing Video ID / URL / Episode fields)")


if __name__ == '__main__':
    main()
