# Green Bengaluru Climate Action — Implementation Plan

## Scope
A beginner-friendly full-stack website for Bengaluru climate action. The first implementation uses a Flask REST API and MongoDB Atlas-compatible repository layer. A plain HTML/CSS/JavaScript frontend consumes the same API shape that a future Android client can use.

## Architecture
- `backend/app.py`: Flask application factory, API routes, validation, demo fallback.
- `backend/config.py`: environment configuration.
- `backend/db.py`: MongoDB connection and a small in-memory fallback for local demo mode.
- `backend/requirements.txt`: Python dependencies.
- `scripts/start.sh`: restore-safe managed runtime startup.
- `frontend/`: static responsive website and browser JavaScript client.
- `public/manus-routes.json`: declared website routes.

## Feature mapping
- Pollution reporting: category, description, location, optional image URL, report status and history.
- Green points: climate action completion records and leaderboard aggregation.
- Volunteer registration: contact details, interests, availability and status.
- AI chatbot: safe starter response service with an integration point for a hosted model later.
- Admin dashboard: review reports and volunteers through demo admin endpoints.

## Design
Three possible directions were considered: forest-field civic utility (0.07), neon eco-tech (0.06), and editorial climate journal (0.05). The chosen direction is **forest-field civic utility**.

- Design movement: practical civic dashboard with warm Bengaluru neighborhood cues.
- Core principles: trustworthy, action-oriented, readable, and mobile-first.
- Color philosophy: deep leaf green signals stewardship; turmeric yellow adds optimism; clay and paper neutrals keep civic information approachable.
- Layout paradigm: a left visual rail and stacked content bands rather than a generic centered card grid.
- Signature elements: leaf-shaped status marks, dotted map-like background, and action cards with bold green headers.
- Interaction: short forms, immediate status feedback, and visible points after an action.
- Animation: subtle lift and fade only; no distracting continuous motion.
- Typography: system sans-serif for reliability and accessibility.
- Brand essence: a practical place for Bengaluru residents to turn climate concern into trackable local action; grounded, hopeful, participatory.
- Brand voice: “Small actions, visible change.” and “Report what your neighborhood needs next.”
- Wordmark: text wordmark paired with a circular leaf-and-road mark made in CSS.
- Signature brand color: `#146c43`.

## Future production work
Add authentication and role-based authorization before public deployment, image upload storage, real AI provider credentials, rate limiting, audit logs, pagination, Android client, automated tests, and deployment secrets.
