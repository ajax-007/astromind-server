# Astro Hub Backend

FastAPI backend for the Astro Hub app, using MySQL with SQLAlchemy 2.x and Alembic.

## Setup

### Create and activate venv

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

### Configure MySQL connection

1) Create a MySQL database named `astro_hub` (or choose a different name).
2) Copy `.env.example` to `.env` and update values:

```powershell
Copy-Item .env.example .env
```

Edit `.env` as needed:

```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=changeme
DB_NAME=astro_hub
```

### Run Alembic migrations

```powershell
alembic upgrade head
```

### Start the server

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Health check:

```
GET http://localhost:8000/api/health
```

