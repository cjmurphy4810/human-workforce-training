// learn/js/search.js
function tokenize(text) {
  if (!text) return [];
  return text.toLowerCase().split(/[\s\-,.:;!?()/]+/).filter(t => t.length > 2);
}

function scoreEpisode(ep, tokens) {
  let score = 0;
  for (const t of tokens) {
    if (ep.title.toLowerCase().includes(t))           score += 10;
    for (const th of ep.themes)
      if (th.toLowerCase().includes(t))               score += 6;
    for (const tp of ep.topics)
      if (tp.toLowerCase().includes(t))               score += 5;
    for (const kw of ep.keywords)
      if (kw.toLowerCase().includes(t))               score += 4;
    if (ep.summary.toLowerCase().includes(t))         score += 2;
  }
  return score;
}

function scoreItem(item, tokens) {
  let score = 0;
  for (const t of tokens) {
    if (item.title.toLowerCase().includes(t))              score += 10;
    for (const tp of (item.topics ?? []))
      if (tp.toLowerCase().includes(t))                    score += 5;
    for (const kw of (item.keywords ?? []))
      if (kw.toLowerCase().includes(t))                    score += 4;
    if ((item.description ?? '').toLowerCase().includes(t)) score += 2;
  }
  return score;
}

function roleTags(ep) {
  const tags = new Set();
  if (ep.relevance.leadership)  { tags.add('executive'); tags.add('manager'); }
  if (ep.relevance.workforce)     tags.add('individual');
  if (ep.relevance.ai)          { tags.add('individual'); tags.add('manager'); tags.add('executive'); }
  return tags;
}

export function query(text, filters, data) {
  const { episodes, books, courses } = data;
  const tokens = tokenize(text);
  const fmt   = filters.format || 'all';
  const role  = filters.role   || 'all';
  const topic = filters.topic  || null;
  const results = [];

  if (fmt === 'all' || fmt === 'episode') {
    for (const ep of episodes) {
      const score = tokens.length ? scoreEpisode(ep, tokens) : 1;
      if (tokens.length && score === 0) continue;
      if (topic && !ep.topics.includes(topic)) continue;
      if (role !== 'all' && !roleTags(ep).has(role)) continue;
      results.push({ type: 'episode', item: ep, score });
    }
  }
  if (fmt === 'all' || fmt === 'book') {
    for (const b of books) {
      const score = tokens.length ? scoreItem(b, tokens) : 1;
      if (tokens.length && score === 0) continue;
      if (topic && !b.topics.includes(topic)) continue;
      results.push({ type: 'book', item: b, score });
    }
  }
  if (fmt === 'all' || fmt === 'course') {
    for (const c of courses) {
      const score = tokens.length ? scoreItem(c, tokens) : 1;
      if (tokens.length && score === 0) continue;
      if (topic && !c.topics.includes(topic)) continue;
      results.push({ type: 'course', item: c, score });
    }
  }

  results.sort((a, b) => b.score - a.score || String(a.item.id).localeCompare(String(b.item.id)));
  return results;
}
