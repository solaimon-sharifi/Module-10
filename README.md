# FastAPI User Service

A minimal FastAPI service with SQLAlchemy, Pydantic, password hashing, and Postgres-backed user creation. Includes tests and CI/CD that builds and pushes a Docker image.

## Features
- SQLAlchemy `User` model with unique `username` and `email`
- Pydantic `UserCreate` (with `EmailStr` and password min length) and `UserRead`
- Password hashing via `passlib[bcrypt]`
- CRUD functions for user creation and lookup
- FastAPI route: `POST /users/` to create users
- Tests: hashing, schema validation, and Postgres-backed integration
- GitHub Actions CI: runs tests, then builds and pushes a Docker image

## Project Structure
```
app/
   __init__.py
   main.py
   models.py
   schemas.py
   security.py
   database.py
   crud.py
tests/
   test_security.py
   test_schemas.py
   test_users_integration.py
.github/
   workflows/
      ci-cd.yml
Dockerfile
requirements.txt
README.md
```

## Local Setup
1) Create and activate a virtualenv, then install deps
```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

2) Start Postgres (example via Docker)
```bash
docker run --name fastapi-users-pg -e POSTGRES_PASSWORD=postgres -e POSTGRES_USER=postgres -p 5432:5432 -d postgres:16
```

3) Set database URL (optional; default connects to `postgres` DB)
```bash
export DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/postgres
```

4) Run the API
```bash
uvicorn app.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` for Swagger UI.

## Running Tests
Ensure Postgres is running (see step 2 above), then:
```bash
export DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/postgres
pytest -q
```

## Docker
Build and run locally:
```bash
docker build -t fastapi-user-svc:local .
docker run --rm -p 8000:8000 \
   -e DATABASE_URL=postgresql+psycopg2://postgres:postgres@host.docker.internal:5432/postgres \
   fastapi-user-svc:local
```

## CI/CD
GitHub Actions workflow `.github/workflows/ci-cd.yml`:
- Spins up a Postgres service
- Installs dependencies and runs tests
- On success (main branch), builds and pushes Docker image to Docker Hub

Required secrets:
- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

Image tags: `${DOCKERHUB_USERNAME}/module10_is601:latest` and `${DOCKERHUB_USERNAME}/module10_is601:${GITHUB_SHA}`.

## API Example
```
POST /users/
{
   "username": "alice",
   "email": "alice@example.com",
   "password": "supersecret123"
}

201 Created
{
   "id": 1,
   "username": "alice",
   "email": "alice@example.com"
}
```

- **Without Docker**:

```bash
python main.py
```

(or update this if the main script is different.)

- **With Docker**:

```bash
docker run -it --rm <image-name>
```

---

# 📝 7. Submission Instructions

After finishing your work:

```bash
git add .
git commit -m "Complete Module X"
git push origin main
```

Then submit the GitHub repository link as instructed.

---

# 🔥 Useful Commands Cheat Sheet

| Action                         | Command                                          |
| ------------------------------- | ------------------------------------------------ |
| Install Homebrew (Mac)          | `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` |
| Install Git                     | `brew install git` or Git for Windows installer |
| Configure Git Global Username  | `git config --global user.name "Your Name"`      |
| Configure Git Global Email     | `git config --global user.email "you@example.com"` |
| Clone Repository                | `git clone <repo-url>`                          |
| Create Virtual Environment     | `python3 -m venv venv`                           |
| Activate Virtual Environment   | `source venv/bin/activate` / `venv\Scripts\activate.bat` |
| Install Python Packages        | `pip install -r requirements.txt`               |
| Build Docker Image              | `docker build -t <image-name> .`                |
| Run Docker Container            | `docker run -it --rm <image-name>`               |
| Push Code to GitHub             | `git add . && git commit -m "message" && git push` |

---

# 📋 Notes

- Install **Homebrew** first on Mac.
- Install and configure **Git** and **SSH** before cloning.
- Use **Python 3.10+** and **virtual environments** for Python projects.
- **Docker** is optional depending on the project.

---

# 📎 Quick Links

- [Homebrew](https://brew.sh/)
- [Git Downloads](https://git-scm.com/downloads)
- [Python Downloads](https://www.python.org/downloads/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [GitHub SSH Setup Guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
