// learn/js/render.js
const NAV = [
  { href: './index.html',          label: 'Home',           id: 'home' },
  { href: './search.html',         label: 'Search',         id: 'search' },
  { href: './topics.html',         label: 'Topics',         id: 'topics' },
  { href: './learning-paths.html', label: 'Learning Paths', id: 'learning-paths' },
  { href: './podcasts.html',       label: 'Podcasts',       id: 'podcasts' },
  { href: './books.html',          label: 'Books',          id: 'books' },
  { href: './courses.html',        label: 'Courses',        id: 'courses' },
  { href: './about.html',          label: 'About',          id: 'about' },
];

function esc(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

export function renderNav(activeId) {
  const links = NAV.map(n =>
    `<a href="${n.href}" class="learn-nav-link${n.id === activeId ? ' learn-nav-link--active' : ''}">${n.label}</a>`
  ).join('');
  return `
    <header class="header">
      <span class="wordmark">The Human Workforce</span>
      <a href="https://thehumanworkforce.com" class="header-link" target="_blank" rel="noopener">thehumanworkforce.com</a>
    </header>
    <nav class="learn-nav"><div class="learn-nav-inner">${links}</div></nav>`;
}

export function renderFooter() {
  return `
    <footer class="footer">
      <span>© 2026 The Human Workforce &nbsp;·&nbsp; <a href="https://thehumanworkforce.com" target="_blank" rel="noopener">thehumanworkforce.com</a></span>
      <a href="https://www.youtube.com/@TheHumanWorkforce" target="_blank" rel="noopener">YouTube Channel →</a>
    </footer>`;
}

export function renderEpisodeCard(ep) {
  const chips = ep.topics.slice(0, 2).map(t => `<span class="badge-chip">${esc(t)}</span>`).join('');
  const summary = ep.summary.length > 140 ? ep.summary.slice(0, 140) + '…' : ep.summary;
  return `
    <div class="episode-card">
      <img class="episode-thumb" src="https://img.youtube.com/vi/${esc(ep.videoId)}/mqdefault.jpg"
           alt="${esc(ep.title)}" loading="lazy">
      <div class="episode-body">
        <div class="episode-meta">
          <span class="badge-ep">Ep. ${esc(ep.id)}</span>${chips}
        </div>
        <h3 class="episode-title">${esc(ep.title)}</h3>
        <p class="episode-summary">${esc(summary)}</p>
        <a href="${esc(ep.youtubeUrl)}" class="btn btn--primary" target="_blank" rel="noopener">Watch on YouTube →</a>
      </div>
    </div>`;
}

export function renderBookCard(book) {
  const chips = book.topics.slice(0, 3).map(t => `<span class="badge-chip">${esc(t)}</span>`).join('');
  const link = book.link
    ? `<a href="${esc(book.link)}" class="btn btn--ghost" target="_blank" rel="noopener">Find this book →</a>`
    : `<a href="https://www.google.com/search?q=${encodeURIComponent(book.title + ' book')}" class="btn btn--ghost" target="_blank" rel="noopener">Search for this book →</a>`;
  return `
    <div class="book-card">
      <h3 class="book-title">${esc(book.title)}</h3>
      <div class="chips">${chips}</div>
      <p class="book-desc">${esc(book.description)}</p>
      ${link}
    </div>`;
}

export function renderCourseCard(course) {
  const chips = course.topics.slice(0, 2).map(t => `<span class="badge-chip">${esc(t)}</span>`).join('');
  const badge = course.status === 'live'
    ? '<span class="badge-live">● Live</span>'
    : '<span class="badge-soon">Coming Soon</span>';
  const cta = course.status === 'live'
    ? `<a href="${esc(course.url)}" class="btn btn--primary" target="_blank" rel="noopener">Launch →</a>`
    : `<button class="btn btn--disabled" disabled>Coming Soon</button>`;
  return `
    <div class="course-card">
      <div class="chips">${badge} ${chips}</div>
      <h3 class="course-title">${esc(course.title)}</h3>
      <p class="course-desc">${esc(course.description)}</p>
      <div class="course-meta"><span>${esc(course.difficulty)}</span><span>${esc(course.estimatedTime)}</span></div>
      ${cta}
    </div>`;
}

export function renderTopicCard(topic) {
  return `
    <a href="./topics.html?id=${encodeURIComponent(topic.id)}" class="topic-card">
      <h3 class="topic-name">${esc(topic.name)}</h3>
      <p class="topic-count">${topic.episodeIds.length} episodes</p>
      ${topic.description ? `<p class="topic-desc">${esc(topic.description)}</p>` : ''}
    </a>`;
}

export function renderPathCard(path) {
  return `
    <a href="./learning-paths.html?id=${encodeURIComponent(path.id)}" class="path-card">
      <p class="path-steps">${path.episodeIds.length} episodes</p>
      <h3 class="path-title">${esc(path.title)}</h3>
      <p class="path-audience">${esc(path.audience)}</p>
    </a>`;
}

export function renderSearchResult({ type, item }) {
  if (type === 'episode') {
    const chips = item.topics.slice(0, 3).map(t => `<span class="badge-chip">${esc(t)}</span>`).join('');
    return `
      <a href="${esc(item.youtubeUrl)}" class="result-card" target="_blank" rel="noopener">
        <img class="result-thumb" src="https://img.youtube.com/vi/${esc(item.videoId)}/mqdefault.jpg" alt="" loading="lazy">
        <div class="result-body">
          <p class="result-format">Episode ${esc(item.id)}</p>
          <p class="result-title">${esc(item.title)}</p>
          <p class="result-summary">${esc(item.summary.slice(0, 120))}…</p>
          <div class="chips" style="margin-top:0.4rem">${chips}</div>
        </div>
      </a>`;
  }
  if (type === 'book') {
    const chips = item.topics.slice(0, 3).map(t => `<span class="badge-chip">${esc(t)}</span>`).join('');
    return `
      <div class="result-card">
        <div class="result-body">
          <p class="result-format">Book</p>
          <p class="result-title">${esc(item.title)}</p>
          <p class="result-summary">${esc(item.description.slice(0, 120))}…</p>
          <div class="chips" style="margin-top:0.4rem">${chips}</div>
        </div>
      </div>`;
  }
  if (type === 'course') {
    const chips = item.topics.slice(0, 3).map(t => `<span class="badge-chip">${esc(t)}</span>`).join('');
    return `
      <div class="result-card">
        <div class="result-body">
          <p class="result-format">Course${item.status === 'live' ? ' · Live' : ' · Coming Soon'}</p>
          <p class="result-title">${esc(item.title)}</p>
          <p class="result-summary">${esc(item.description.slice(0, 120))}…</p>
          <div class="chips" style="margin-top:0.4rem">${chips}</div>
        </div>
      </div>`;
  }
  return '';
}
