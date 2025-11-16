
# Joystar Driving School — Deploy Guide

Frontend: /frontend (static) — deploy to Vercel, Netlify, GitHub Pages, or any static host.
Backend: /backend (FastAPI) — deploy to Render, Railway, or Docker host. Use MongoDB Atlas for production and set MONGO_URI.

Vercel steps:
1. Push repo to GitHub.
2. Create a new Vercel project, connect the repo.
3. Set Environment Variable BACKEND_URL to your backend public URL.
4. Deploy — Vercel will serve files from /frontend via vercel.json.

Render (backend) steps:
- Use the provided Dockerfile or run uvicorn backend.main:app

Local test with docker-compose:
- docker-compose up --build
