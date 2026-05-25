"""Seed german-nouns-service RBAC for LanguageApp-GermanNounsSvc.

Revision ID: 20260525_0004
Revises: 20260429_0003
Create Date: 2026-05-25

Inserts service ``german-nouns-service`` with roles ``german-nouns-user`` and ``admin``,
then assigns both roles and the service to the seed admin user (matched by ADMIN_EMAIL).
"""
from __future__ import annotations

import os
import uuid
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from dotenv import load_dotenv
from sqlalchemy.dialects.mssql import UNIQUEIDENTIFIER

revision: str = "20260525_0004"
down_revision: Union[str, Sequence[str], None] = "20260429_0003"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

# Stable GUIDs — documented here so that the service's .env_template SERVICE_ID
# can be set to GERMAN_NOUNS_SERVICE_ID without running the migration first.
GERMAN_NOUNS_SERVICE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000001")
GERMAN_NOUNS_USER_ROLE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000011")
GERMAN_NOUNS_ADMIN_ROLE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000012")


def upgrade() -> None:
    load_dotenv()
    services_table = sa.table(
        "services",
        sa.column("id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("name", sa.String(50)),
        sa.column("description", sa.String(255)),
        sa.column("is_active", sa.Boolean),
        sa.column("url", sa.String(255)),
        sa.column("port", sa.Integer),
    )
    op.bulk_insert(
        services_table,
        [
            {
                "id": GERMAN_NOUNS_SERVICE_ID,
                "name": "german-nouns-service",
                "description": "LanguageApp German Nouns API — practice articles, singular and plural forms",
                "is_active": True,
                "url": None,
                "port": None,
            }
        ],
    )

    roles_table = sa.table(
        "roles",
        sa.column("id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("service_id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("name", sa.String(50)),
        sa.column("description", sa.String(200)),
        sa.column("is_active", sa.Boolean),
    )
    op.bulk_insert(
        roles_table,
        [
            {
                "id": GERMAN_NOUNS_USER_ROLE_ID,
                "service_id": GERMAN_NOUNS_SERVICE_ID,
                "name": "german-nouns-user",
                "description": "Can use the German Nouns API",
                "is_active": True,
            },
            {
                "id": GERMAN_NOUNS_ADMIN_ROLE_ID,
                "service_id": GERMAN_NOUNS_SERVICE_ID,
                "name": "admin",
                "description": "Administrator for German Nouns service",
                "is_active": True,
            },
        ],
    )

    admin_email = os.getenv("ADMIN_EMAIL", "admin@email.com")
    conn = op.get_bind()
    row = conn.execute(
        sa.text("SELECT id FROM users WHERE email = :email AND COALESCE(is_deleted, 0) = 0"),
        {"email": admin_email},
    ).fetchone()
    admin_id = row[0] if row else None

    if admin_id is not None:
        user_roles_table = sa.table(
            "user_roles",
            sa.column("id", UNIQUEIDENTIFIER(as_uuid=True)),
            sa.column("user_id", UNIQUEIDENTIFIER(as_uuid=True)),
            sa.column("role_id", UNIQUEIDENTIFIER(as_uuid=True)),
        )
        op.bulk_insert(
            user_roles_table,
            [
                {
                    "id": uuid.uuid4(),
                    "user_id": admin_id,
                    "role_id": GERMAN_NOUNS_USER_ROLE_ID,
                },
                {
                    "id": uuid.uuid4(),
                    "user_id": admin_id,
                    "role_id": GERMAN_NOUNS_ADMIN_ROLE_ID,
                },
            ],
        )
        user_services_table = sa.table(
            "user_services",
            sa.column("id", UNIQUEIDENTIFIER(as_uuid=True)),
            sa.column("user_id", UNIQUEIDENTIFIER(as_uuid=True)),
            sa.column("service_id", UNIQUEIDENTIFIER(as_uuid=True)),
        )
        op.bulk_insert(
            user_services_table,
            [
                {
                    "id": uuid.uuid4(),
                    "user_id": admin_id,
                    "service_id": GERMAN_NOUNS_SERVICE_ID,
                }
            ],
        )


def downgrade() -> None:
    r1, r2 = str(GERMAN_NOUNS_USER_ROLE_ID), str(GERMAN_NOUNS_ADMIN_ROLE_ID)
    sid = str(GERMAN_NOUNS_SERVICE_ID)
    op.execute(sa.text(f"DELETE FROM user_roles WHERE role_id IN ('{r1}', '{r2}')"))
    op.execute(sa.text(f"DELETE FROM user_services WHERE service_id = '{sid}'"))
    op.execute(sa.text(f"DELETE FROM roles WHERE service_id = '{sid}'"))
    op.execute(sa.text(f"DELETE FROM services WHERE id = '{sid}'"))
