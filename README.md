# Django Docker Project

Production-oriented Django project running with:

- Django and Gunicorn
- PostgreSQL
- Redis
- Django REST Framework
- OpenAPI and Swagger API documentation
- Filtering and search for API resources
- Debug Toolbar and useful Django Extensions commands in development
- Celery worker and beat
- Docker Compose

## Requirements

Install:

- Docker Desktop
- Docker Compose v2
- Git

Check installation:

```bash
docker --version
docker compose version
```

## 1. Configure environment

Create your local environment file.

Linux/macOS/Git Bash:

```bash
cp .env.example .env
```

PowerShell:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set at least:

```env
DEBUG=False
SECRET_KEY=replace-with-a-long-random-secret
POSTGRES_PASSWORD=replace-with-a-strong-password
DATABASE_URL=postgresql://django:replace-with-a-strong-password@db:5432/django
```

Never commit `.env` to Git.

## 2. Build the application image

```bash
docker compose build
```

The Dockerfile installs dependencies, copies the project, and collects static files.

## 3. Run database migrations

Start PostgreSQL and Redis first:

```bash
docker compose up -d db redis
```

Run migrations:

```bash
docker compose run --rm web python manage.py migrate
```

## 4. Start the production application

```bash
docker compose up -d web db redis
```

The application is available at:

- http://localhost:8000/
- http://localhost:8000/admin/
- http://localhost:8000/health/

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f web
```

## Development mode

Development mode mounts your source code and runs Django's autoreloading server:

```bash
docker compose --profile dev up dev db redis
```

Open http://localhost:8000/.

To enable Django debugging tools, set `DEBUG=True` in `.env`, then restart the development service. The Debug Toolbar appears at:

```text
/__debug__/
```

Useful Django Extensions commands include:

```bash
docker compose run --rm dev python manage.py shell_plus
docker compose run --rm dev python manage.py show_urls
```

Keep `DEBUG=False` and do not expose the Debug Toolbar in production.

Run a command inside the development image:

```bash
docker compose run --rm dev python manage.py shell
```

## Django commands

```bash
# Create migrations after changing models
docker compose run --rm web python manage.py makemigrations

# Apply migrations
docker compose run --rm web python manage.py migrate

# Create an admin account
docker compose run --rm web python manage.py createsuperuser

# Open Django shell
docker compose run --rm web python manage.py shell

# Run tests
docker compose run --rm web python manage.py test

# Check production settings
docker compose run --rm web python manage.py check --deploy

# Collect static files
docker compose run --rm web python manage.py collectstatic --noinput
```

## REST API

The `api` app provides a `Task` resource through Django REST Framework:

```text
GET     /api/v1/tasks/
POST    /api/v1/tasks/
GET     /api/v1/tasks/<id>/
PATCH   /api/v1/tasks/<id>/
DELETE  /api/v1/tasks/<id>/
```

Task filtering and search:

```text
/api/v1/tasks/?completed=true
/api/v1/tasks/?search=deploy
/api/v1/tasks/?ordering=-created_at
```

API documentation:

- Swagger UI: http://localhost:8000/api/docs/
- Simple Swagger URL: http://localhost:8000/swagger/
- OpenAPI schema: http://localhost:8000/api/schema/

Read requests are public. Creating, updating, and deleting tasks require authentication.

Browsable API login:

```text
/api-auth/login/
```

Run API tests:

```bash
docker compose run --rm web python manage.py test api
```

## CORS

CORS is controlled by `.env`:

```env
CORS_ALLOW_ALL_ORIGINS=True
CORS_ALLOW_CREDENTIALS=True
```

This is convenient for development. For production, restrict origins:

```env
CORS_ALLOW_ALL_ORIGINS=False
CORS_ALLOWED_ORIGINS=https://frontend.example.com
```

## Celery

Start the background worker and scheduler:

```bash
docker compose --profile worker up -d worker beat
```

View worker logs:

```bash
docker compose logs -f worker beat
```

## Stop the project

Stop containers without deleting data:

```bash
docker compose down
```

Stop containers and remove PostgreSQL/Redis volumes. This deletes database data:

```bash
docker compose down -v
```

## Rebuild after dependency changes

```bash
docker compose build --no-cache
docker compose up -d web db redis
```

## Production checklist

Before deploying:

1. Set a strong `SECRET_KEY`.
2. Set a strong PostgreSQL password.
3. Keep `DEBUG=False`.
4. Configure real `ALLOWED_HOSTS`.
5. Configure `CSRF_TRUSTED_ORIGINS`.
6. Set `CORS_ALLOW_ALL_ORIGINS=False`.
7. Set exact `CORS_ALLOWED_ORIGINS` values.
8. Put HTTPS and a reverse proxy/load balancer in front of Gunicorn.
9. Back up PostgreSQL.
10. Do not commit `.env` or production secrets.
