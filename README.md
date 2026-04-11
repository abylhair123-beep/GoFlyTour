# GoFlyTour Travel Agency Platform

Fullstack туристическая платформа (FastAPI + React + PostgreSQL + Redis + Docker).

## Stack
- Backend: FastAPI, SQLAlchemy 2, Alembic, PostgreSQL, Redis, JWT, passlib, pytest
- Frontend: React, TypeScript, Vite, React Router, Axios, Zustand
- Infra: Docker, docker-compose, Nginx

## Run with Docker
```bash
cp .env.example .env
docker compose up --build
```
API: `http://localhost/api/v1`, Frontend: `http://localhost`

## Local backend run
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
python -m app.seed
uvicorn app.main:app --reload
```

## Local frontend run
```bash
cd frontend
npm install
npm run dev
```

## Migrations
```bash
cd backend
alembic upgrade head
```

## Seed
```bash
cd backend
python -m app.seed
```

## Test accounts
- admin@gofly.local / Admin123!
- manager@gofly.local / Manager123!
- john@gofly.local / User12345

## Roles
- user
- manager
- admin

## Main endpoints
- Auth: `/api/v1/auth/*`
- Tours: `/api/v1/tours`
- Bookings: `/api/v1/bookings`
- Reviews: `/api/v1/reviews`
- Payments: `/api/v1/payments`
- Favorites: `/api/v1/favorites`
- Admin: `/api/v1/admin/*`
- Manager: `/api/v1/manager/*`
