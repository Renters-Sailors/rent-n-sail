import os
import subprocess
from pathlib import Path

import psycopg
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.engine import make_url
from testcontainers.community.postgres import PostgresContainer


@pytest.fixture(scope="session")
def client():
    database_dir = Path(__file__).resolve().parents[2] / "database"

    with PostgresContainer(
        "postgres:18", dbname="rent_n_sail_test", driver=None
    ) as postgres:
        owner_url = postgres.get_connection_url()
        with psycopg.connect(owner_url, autocommit=True) as conn:
            conn.execute("CREATE ROLE rent_n_sail_app LOGIN PASSWORD 'test'")

        subprocess.run(
            ["uv", "run", "alembic", "upgrade", "head"],
            cwd=database_dir,
            env={**os.environ, "DATABASE_URL": owner_url},
            check=True,
        )

        app_url = make_url(owner_url).set(
            drivername="postgresql+asyncpg",
            username="rent_n_sail_app",
            password="test",
        )
        with pytest.MonkeyPatch.context() as env:
            env.setenv("DATABASE_URL", app_url.render_as_string(hide_password=False))
            from main import app

            yield TestClient(app)
