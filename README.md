# Green Bengaluru Climate Action

A beginner-friendly Flask + MongoDB Atlas + HTML/CSS/JavaScript starter for the website and future Android app.

## 1. Install on Windows 11

Install Python 3.11+ and Git. Create a MongoDB Atlas account, create a free cluster, create a database user, and add your current IP under **Network Access**.

Open PowerShell:

```powershell
cd C:\Users\YOUR_NAME\greenblr
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
Copy-Item backend\.env.example backend\.env
notepad backend\.env
```

In `backend/.env`, replace the MongoDB URI with the connection string from Atlas. Keep the password URL-safe; encode special characters such as `@` as `%40`.

## 2. Start the backend

```powershell
.\.venv\Scripts\Activate.ps1
python -m backend.app
```

Open `http://localhost:5000`. The website and API are served by the same Flask process. API health is at `http://localhost:5000/api/health`.

If `MONGODB_URI` is empty or Atlas cannot be reached, the app uses a temporary in-memory demo store. Data disappears when the server restarts. Atlas is required for persistence.

## 3. Main API endpoints

- `GET /api/health`
- `POST /api/reports` with `category`, `description`, `location`, optional `image_url`
- `GET /api/reports`
- `POST /api/volunteers` with `name`, `email`, `phone`, `interests`, `availability`
- `GET /api/volunteers`
- `POST /api/actions/complete` with `name`, `action`, `points`
- `GET /api/leaderboard`
- `POST /api/chat` with `message`
- `PATCH /api/admin/reports/<id>` and `/api/admin/volunteers/<id>` using `X-Admin-Key`

## 4. Team split for six members

1. Backend/API and validation.
2. MongoDB schema, indexes, and backups.
3. Frontend layout and accessibility.
4. Pollution reports and moderation.
5. Volunteer, points, and leaderboard features.
6. Android client, testing, documentation, and deployment.

## 5. Production warnings

This starter intentionally has a simple admin-key demonstration. Before public deployment add user login, hashed passwords, role-based authorization, rate limiting, CSRF protection where applicable, image storage, server-side pagination, audit logs, automated tests, HTTPS, and secret management. Do not commit `.env`.

## 6. Optional Docker run

After adding a production `.env` through your deployment provider, build and run the container with:

```powershell
docker build -t green-bengaluru .
docker run --env-file backend\.env -p 3000:3000 green-bengaluru
```
