// learn/js/data.js
let _cache = null;

export async function loadData() {
  if (_cache) return _cache;
  const [episodes, books, courses, topics, learningPaths] = await Promise.all([
    fetch('./data/episodes.json').then(r => r.json()),
    fetch('./data/books.json').then(r => r.json()),
    fetch('./data/courses.json').then(r => r.json()),
    fetch('./data/topics.json').then(r => r.json()),
    fetch('./data/learning-paths.json').then(r => r.json()),
  ]);
  _cache = { episodes, books, courses, topics, learningPaths };
  return _cache;
}
