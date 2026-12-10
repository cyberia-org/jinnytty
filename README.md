# Jinnytty — Creator Portfolio (`https://youtube.com/@jinnytty`)

Frontend portfolio for South Korean IRL travel & variety creator **Jinnytty** (`https://youtube.com/@jinnytty`), engineered with **Tailwind CSS**, **HTMX**, and **CSS3** using direct vendored packages (zero active CDN runtime dependencies; verified backup CDN links preserved in `vendor/cdn-backups.json`).

**Live Site (GitHub Pages):** https://cyberia-org.github.io/jinnytty/

## Engineering Documentation

- [SDLC](docs/developer/01-SDLC.md) — Iterative Agile + Red-Green-Refactor TDD & packaging policy
- [SDD](docs/developer/02-SDD.md) — Hypermedia HTMX + Tailwind CSS + CSS3 architecture
- [Agile Sprint Run](docs/developer/03-AGILE-SPRINT-RUN.md) — Sprint backlog, acceptance criteria, and TDD execution log

## Local Preview & Tests

```bash
# Run the full TDD verification suite
python3 -m unittest discover -s tests -v

# Preview locally over HTTP (required for HTMX partial fetches)
python3 -m http.server 8080
```
