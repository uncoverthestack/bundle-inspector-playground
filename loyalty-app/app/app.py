"""Look up a loyalty member and add points."""

import os

import psycopg
from databricks.sdk import WorkspaceClient
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Loyalty desk")
workspace = WorkspaceClient()

# Databricks sets PGHOST, PGDATABASE and PGUSER from the app's loyalty-db resource.
SCHEMA = "loyalty_desk"
STILL_VALID = f"{SCHEMA}.points.last_earned > current_date - INTERVAL '1 year'"


def connect():
    # The password is a short-lived token, so ask for one each time.
    token = workspace.config.oauth_token().access_token
    return psycopg.connect(
        host=os.environ["PGHOST"],
        dbname=os.environ["PGDATABASE"],
        user=os.environ["PGUSER"],
        password=token,
        sslmode="require",
    )


@app.on_event("startup")
def create_table():
    with connect() as db:
        db.execute(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA}")
        db.execute(
            f"CREATE TABLE IF NOT EXISTS {SCHEMA}.points (member_id BIGINT PRIMARY KEY, points INT NOT NULL)"
        )
        db.execute(
            f"ALTER TABLE {SCHEMA}.points ADD COLUMN IF NOT EXISTS last_earned DATE NOT NULL DEFAULT current_date"
        )


@app.get("/members/{member_id}")
def read_member(member_id: int):
    with connect() as db:
        row = db.execute(
            f"SELECT CASE WHEN {STILL_VALID} THEN points ELSE 0 END FROM {SCHEMA}.points WHERE member_id = %s",
            [member_id],
        ).fetchone()
    if row is None:
        raise HTTPException(404, "This member has no points yet")
    return {"member_id": member_id, "points": row[0]}


@app.post("/members/{member_id}/points/{points}")
def add_points(member_id: int, points: int):
    with connect() as db:
        row = db.execute(
            f"""
            INSERT INTO {SCHEMA}.points VALUES (%s, %s)
            ON CONFLICT (member_id) DO UPDATE SET
              points = CASE WHEN {STILL_VALID} THEN {SCHEMA}.points.points ELSE 0 END + EXCLUDED.points,
              last_earned = current_date
            RETURNING points
            """,
            [member_id, points],
        ).fetchone()
    return {"member_id": member_id, "points": row[0]}
