# Prototype 2 — Flask + SQLite (Server-rendered, Fluent UI)

- Tech stack: Python Flask, SQLite, Fluent UI Web Components (via CDN)
- Architecture: Server-rendered multi-page app (Jinja templates)
- Variation dimensions: Python vs JS, server-rendered vs SPA, Fluent vs Material

Run locally
1) Create DB: `cd Unified-AI-Workspace/prototypes/prototype-2-flask-fluent && python3 seed_db.py`
2) Install deps: `pip3 install -r requirements.txt`
3) Start: `python3 app.py` then open `http://localhost:5002`

Notes
- Data is loaded from `data/templates.json` into `templates.db` by `seed_db.py`.
- Filters: search, course, professor.
- Pages: list view `/`, detail view `/template/<id>`.

