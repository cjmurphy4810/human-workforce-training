# The Human Workforce — Training Portal

Portal page and learning finder for The Human Workforce. Hosted on GitHub Pages.

## Modules

| Module | Status | URL |
|--------|--------|-----|
| Human Workforce Learning Finder | Live | /learn/ |
| AIGP Slide Narrator & Training Coach | Live | https://aigp-slide-narrator.fly.dev |
| Workforce Interaction Evaluator | Coming Soon | — |
| Cybersecurity Phishing Escalation Trainer | Coming Soon | — |

## Human Workforce Learning Finder (`learn/`)

A searchable library of Human Workforce podcast episodes, books, and courses — organized by topic, role, and learning path. Powered by real episode data from HumanWorkforceVault.

### Local Development

ES modules require a server (not `file://`):

```bash
python -m http.server 8080
# Open http://localhost:8080/
# Learning Finder: http://localhost:8080/learn/
```

### Regenerating Episode Data

When new episodes are added to HumanWorkforceVault:

```bash
python learn/scripts/build_data.py
git add learn/data/episodes.json learn/data/topics.json
git commit -m "chore: regenerate episode data"
```

### Adding a New Book

Edit `learn/data/books.json`. Add an object:

```json
{
  "id": "b005",
  "title": "Book Title",
  "description": "One paragraph description.",
  "topics": ["Agentic AI", "Leadership"],
  "roles": ["executive", "manager"],
  "link": null,
  "relatedEpisodes": ["001", "005"],
  "keywords": ["keyword1", "keyword2"]
}
```

### Adding a New Course

Edit `learn/data/courses.json`. Set `"status": "live"` and provide `"url"` when the module launches.

### Adding a New Learning Path

Edit `learn/data/learning-paths.json`. Reference existing episode IDs (from `episodes.json`), book IDs (from `books.json`), and course IDs (from `courses.json`).

### Adding a Module Card to the Portal

1. Add a new `.module-card` block in `index.html`
2. Change its badge from `badge--soon` to `badge--live` when live
3. Update the `href` on its CTA button to the deployed module URL
4. Update this README's module table

## Deployment

Push to `main`. GitHub Pages deploys automatically from the repo root. No build step required.
