import sys, os, textwrap, unittest
sys.path.insert(0, os.path.dirname(__file__))
from build_data import parse_episode_text, parse_master_index_text, slugify

SAMPLE_EPISODE = textwrap.dedent("""
    # Summary: What If AI Made You More Valuable, Not Less?

    **Video ID:** sJL-9LIgSz4
    **URL:** https://www.youtube.com/watch?v=sJL-9LIgSz4
    **Episode:** 001
    **Source:** youtube/transcripts/episode-001.md

    ---

    # Executive Summary

    This episode challenges the widespread anxiety that AI will render experienced professionals obsolete.
    It reframes the technology as an amplifier of existing knowledge and wisdom.

    # Key Themes

    - **Career Transformation Over Career Disruption** — Reframing AI as opportunity
    - **Leverage and Amplification** — Using AI to scale expertise

    # Key Findings

    - Experienced professionals possess irreplaceable judgment

    # Human Workforce Relevance

    **AI:** Demonstrates how professionals can leverage AI as a force multiplier.

    **Workforce:** Speaks to mid-career professionals experiencing displacement anxiety.

    **Leadership:** Executives should cultivate AI supervision competencies.

    **Risk & Governance:** Human supervision of AI outputs highlights governance necessity.

    **Business Continuity:** Organizations preserving institutional knowledge improve resilience.
""").strip()

SAMPLE_MASTER_INDEX = textwrap.dedent("""
    # Human Workforce Master Index

    ## Episodes by Topic

    ### Agentic AI

    - [Agentic AI in the Corporate Arena](youtube/summaries/episode-005.md) — Episode 005
    - [When AI Agents Go Rogue](youtube/summaries/episode-024.md) — Episode 024

    ### Automation

    - [What If AI Made You More Valuable](youtube/summaries/episode-001.md) — Episode 001
    - [Agentic AI in the Corporate Arena](youtube/summaries/episode-005.md) — Episode 005
""").strip()


class TestParseEpisode(unittest.TestCase):
    def setUp(self):
        self.ep = parse_episode_text(SAMPLE_EPISODE)

    def test_video_id(self):
        self.assertEqual(self.ep['videoId'], 'sJL-9LIgSz4')

    def test_url(self):
        self.assertEqual(self.ep['youtubeUrl'], 'https://www.youtube.com/watch?v=sJL-9LIgSz4')

    def test_episode_id(self):
        self.assertEqual(self.ep['id'], '001')

    def test_title(self):
        self.assertEqual(self.ep['title'], 'What If AI Made You More Valuable, Not Less?')

    def test_summary_not_empty(self):
        self.assertGreater(len(self.ep['summary']), 20)

    def test_themes_extracted(self):
        self.assertIn('Career Transformation Over Career Disruption', self.ep['themes'])
        self.assertIn('Leverage and Amplification', self.ep['themes'])

    def test_relevance_keys(self):
        for key in ('ai', 'workforce', 'leadership', 'risk', 'businessContinuity'):
            self.assertIn(key, self.ep['relevance'])

    def test_relevance_ai_not_empty(self):
        self.assertGreater(len(self.ep['relevance']['ai']), 10)

    def test_keywords_derived(self):
        self.assertIsInstance(self.ep['keywords'], list)
        self.assertGreater(len(self.ep['keywords']), 0)

    def test_topics_empty_initially(self):
        self.assertEqual(self.ep['topics'], [])


class TestParseMasterIndex(unittest.TestCase):
    def test_topic_names(self):
        result = parse_master_index_text(SAMPLE_MASTER_INDEX)
        names = [t['name'] for t in result]
        self.assertIn('Agentic AI', names)
        self.assertIn('Automation', names)

    def test_episode_ids_under_topic(self):
        result = parse_master_index_text(SAMPLE_MASTER_INDEX)
        agentic = next(t for t in result if t['name'] == 'Agentic AI')
        self.assertIn('005', agentic['episodeIds'])
        self.assertIn('024', agentic['episodeIds'])

    def test_topic_ids_are_slugified(self):
        result = parse_master_index_text(SAMPLE_MASTER_INDEX)
        agentic = next(t for t in result if t['name'] == 'Agentic AI')
        self.assertEqual(agentic['id'], 'agentic-ai')


class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify('Agentic AI'), 'agentic-ai')

    def test_ampersand(self):
        self.assertEqual(slugify('Risk & Governance'), 'risk-governance')

    def test_spaces_and_caps(self):
        self.assertEqual(slugify('Future of Work'), 'future-of-work')


if __name__ == '__main__':
    unittest.main()
