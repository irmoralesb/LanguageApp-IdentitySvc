"""Add language/module metadata to services and seed German modules.

Revision ID: 20260519_0004
Revises: 20260429_0003
Create Date: 2026-05-19
"""
from __future__ import annotations

import os
import uuid
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from dotenv import load_dotenv
from sqlalchemy.dialects.mssql import UNIQUEIDENTIFIER

revision: str = "20260519_0004"
down_revision: Union[str, Sequence[str], None] = "20260429_0003"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

GERMAN_NOUNS_SERVICE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000001")
GERMAN_NOUNS_USER_ROLE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000011")
GERMAN_NOUNS_ADMIN_ROLE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000012")

GERMAN_VERBS_SERVICE_ID = uuid.UUID("c0000005-0000-0000-0000-000000000001")
GERMAN_VERBS_USER_ROLE_ID = uuid.UUID("c0000005-0000-0000-0000-000000000011")
GERMAN_VERBS_ADMIN_ROLE_ID = uuid.UUID("c0000005-0000-0000-0000-000000000012")

ENGLISH_MODULE_BACKFILL = [
    ("identity-service", "en", "identity", 0),
    ("prepositions-service", "en", "prepositions", 20),
    ("chat-practice-service", "en", "chat-practice", 30),
    ("phrasalverbs-service", "en", "phrasal-verbs", 10),
]


def upgrade() -> None:
    op.add_column(
        "services",
        sa.Column("language_code", sa.String(10), nullable=True),
    )
    op.add_column(
        "services",
        sa.Column("module_key", sa.String(50), nullable=True),
    )
    op.add_column(
        "services",
        sa.Column("display_order", sa.Integer(), nullable=True),
    )

    conn = op.get_bind()
    for name, lang, module_key, display_order in ENGLISH_MODULE_BACKFILL:
        conn.execute(
            sa.text(
                """
                UPDATE services
                SET language_code = :lang,
                    module_key = :module_key,
                    display_order = :display_order
                WHERE name = :name
                """
            ),
            {
                "name": name,
                "lang": lang,
                "module_key": module_key,
                "display_order": display_order,
            },
        )

    services_table = sa.table(
        "services",
        sa.column("id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("name", sa.String(50)),
        sa.column("description", sa.String(255)),
        sa.column("is_active", sa.Boolean),
        sa.column("url", sa.String(255)),
        sa.column("port", sa.Integer),
        sa.column("language_code", sa.String(10)),
        sa.column("module_key", sa.String(50)),
        sa.column("display_order", sa.Integer),
    )
    op.bulk_insert(
        services_table,
        [
            {
                "id": GERMAN_NOUNS_SERVICE_ID,
                "name": "german-nouns-service",
                "description": "LanguageApp German nouns practice API",
                "is_active": True,
                "url": None,
                "port": None,
                "language_code": "de",
                "module_key": "german-nouns",
                "display_order": 10,
            },
            {
                "id": GERMAN_VERBS_SERVICE_ID,
                "name": "german-verbs-service",
                "description": "LanguageApp German verbs practice API",
                "is_active": True,
                "url": None,
                "port": None,
                "language_code": "de",
                "module_key": "german-verbs",
                "display_order": 20,
            },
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
                "description": "Can use the German nouns practice API",
                "is_active": True,
            },
            {
                "id": GERMAN_NOUNS_ADMIN_ROLE_ID,
                "service_id": GERMAN_NOUNS_SERVICE_ID,
                "name": "admin",
                "description": "Catalog administrator for German nouns service",
                "is_active": True,
            },
            {
                "id": GERMAN_VERBS_USER_ROLE_ID,
                "service_id": GERMAN_VERBS_SERVICE_ID,
                "name": "german-verbs-user",
                "description": "Can use the German verbs practice API",
                "is_active": True,
            },
            {
                "id": GERMAN_VERBS_ADMIN_ROLE_ID,
                "service_id": GERMAN_VERBS_SERVICE_ID,
                "name": "admin",
                "description": "Catalog administrator for German verbs service",
                "is_active": True,
            },
        ],
    )

    load_dotenv()
    admin_email = os.getenv("ADMIN_EMAIL", "admin@email.com")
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
                {"id": uuid.uuid4(), "user_id": admin_id, "role_id": GERMAN_NOUNS_USER_ROLE_ID},
                {"id": uuid.uuid4(), "user_id": admin_id, "role_id": GERMAN_NOUNS_ADMIN_ROLE_ID},
                {"id": uuid.uuid4(), "user_id": admin_id, "role_id": GERMAN_VERBS_USER_ROLE_ID},
                {"id": uuid.uuid4(), "user_id": admin_id, "role_id": GERMAN_VERBS_ADMIN_ROLE_ID},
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
                {"id": uuid.uuid4(), "user_id": admin_id, "service_id": GERMAN_NOUNS_SERVICE_ID},
                {"id": uuid.uuid4(), "user_id": admin_id, "service_id": GERMAN_VERBS_SERVICE_ID},
            ],
        )


def downgrade() -> None:
    r_ids = [
        str(GERMAN_NOUNS_USER_ROLE_ID),
        str(GERMAN_NOUNS_ADMIN_ROLE_ID),
        str(GERMAN_VERBS_USER_ROLE_ID),
        str(GERMAN_VERBS_ADMIN_ROLE_ID),
    ]
    s_ids = [str(GERMAN_NOUNS_SERVICE_ID), str(GERMAN_VERBS_SERVICE_ID)]
    role_in = ", ".join(f"'{r}'" for r in r_ids)
    svc_in = ", ".join(f"'{s}'" for s in s_ids)
    op.execute(sa.text(f"DELETE FROM user_roles WHERE role_id IN ({role_in})"))
    op.execute(sa.text(f"DELETE FROM user_services WHERE service_id IN ({svc_in})"))
    op.execute(sa.text(f"DELETE FROM roles WHERE service_id IN ({svc_in})"))
    op.execute(sa.text(f"DELETE FROM services WHERE id IN ({svc_in})"))
    op.drop_column("services", "display_order")
    op.drop_column("services", "module_key")
    op.drop_column("services", "language_code")
