# goit-devops-hw-04 — Django + PostgreSQL + Nginx in Docker

A Django web app that stores its data in PostgreSQL and sits behind an Nginx reverse proxy. Docker Compose runs all three services.

## Structure

```
.
├── core/               # Django app (the home page view checks the DB connection)
├── myproject/          # Django project (settings, urls, wsgi)
├── nginx/nginx.conf    # Nginx reverse proxy config
├── Dockerfile          # Image for Django (Python 3.12)
├── docker-compose.yml  # Services: web, db, nginx
├── requirements.txt
└── manage.py
```

## Services

| Service | Image              | Description                                                   |
|---------|--------------------|---------------------------------------------------------------|
| `web`   | built from Dockerfile | Django app on port 8000 (network alias `django`)           |
| `db`    | `postgres:16-alpine`  | PostgreSQL database, data kept in the `postgres_data` volume |
| `nginx` | `nginx:alpine`        | Takes requests on port 80 and passes them to `django:8000`   |

## Run

```bash
docker-compose up -d
```

Optional: copy `.env.example` to `.env` to change the database credentials.

Migrations run automatically when the `web` container starts.

## Check

- Open http://localhost. The page shows "Hello from Django in Docker!" and the PostgreSQL version, which confirms that the database connection works.
- Status of the containers: `docker-compose ps`
- Logs: `docker-compose logs web`

## Stop

```bash
docker-compose down       # stop the containers
docker-compose down -v    # also delete the database volume
```
