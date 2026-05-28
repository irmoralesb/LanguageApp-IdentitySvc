"""Seed aggregate English and Deutsch service catalogs.

Revision ID: 20260526_0006
Revises: 20260525_0005
Create Date: 2026-05-26

Adds the service catalog rows used by the web app and consumer services:
``english-service`` and ``deutsch-service``. The service IDs come from each
service's .env file. The seed also creates roles, permission catalog rows,
role-permission links, and assigns the seed admin user to both services.
"""
from __future__ import annotations

import os
import uuid
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from dotenv import load_dotenv
from sqlalchemy.dialects.mssql import UNIQUEIDENTIFIER

revision: str = "20260526_0006"
down_revision: Union[str, Sequence[str], None] = "20260525_0005"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

ENGLISH_SERVICE_ID = uuid.UUID("c0000000-0000-0000-0000-000000000001")
ENGLISH_USER_ROLE_ID = uuid.UUID("c0000000-0000-0000-0000-000000000011")
ENGLISH_ADMIN_ROLE_ID = uuid.UUID("c0000000-0000-0000-0000-000000000012")

DEUTSCH_SERVICE_ID = uuid.UUID("c0000000-0000-0000-0000-000000000002")
DEUTSCH_USER_ROLE_ID = uuid.UUID("c0000000-0000-0000-0000-000000000021")
DEUTSCH_ADMIN_ROLE_ID = uuid.UUID("c0000000-0000-0000-0000-000000000022")

ENGLISH_PERMISSIONS = [
    ("000000001001", "Read Languages", "language", "read", "Can list supported languages"),
    ("000000001002", "Read Profile", "profile", "read", "Can read the English learning profile"),
    ("000000001003", "Update Profile", "profile", "update", "Can update the English learning profile"),
    ("000000001004", "Add Learning Language", "learning-language", "assign", "Can add learning languages"),
    ("000000001005", "Remove Learning Language", "learning-language", "unassign", "Can remove learning languages"),
    ("000000001006", "Read Practice Terms", "practice-term", "read", "Can read preposition practice terms"),
    ("000000001007", "Create Practice Term", "practice-term", "create", "Can create custom preposition practice terms"),
    ("000000001008", "Update Practice Term", "practice-term", "update", "Can update preposition catalog terms"),
    ("000000001009", "Delete Practice Term", "practice-term", "delete", "Can delete preposition catalog terms"),
    ("000000001010", "Read Phrasal Verbs", "phrasal-verb", "read", "Can read phrasal verb catalog entries"),
    ("000000001011", "Create Phrasal Verb", "phrasal-verb", "create", "Can create custom phrasal verbs"),
    ("000000001012", "Update Phrasal Verb", "phrasal-verb", "update", "Can update phrasal verb catalog entries"),
    ("000000001013", "Delete Phrasal Verb", "phrasal-verb", "delete", "Can delete phrasal verb catalog entries"),
    ("000000001014", "Generate Preposition Exercise", "preposition-exercise", "generate", "Can generate preposition exercises"),
    ("000000001015", "Evaluate Preposition Exercise", "preposition-exercise", "evaluate", "Can evaluate preposition exercises"),
    ("000000001016", "Read Preposition Exercise", "preposition-exercise", "read", "Can read preposition exercise history and stats"),
    ("000000001017", "Generate Phrasal Verb Exercise", "phrasal-verb-exercise", "generate", "Can generate phrasal verb exercises"),
    ("000000001018", "Evaluate Phrasal Verb Exercise", "phrasal-verb-exercise", "evaluate", "Can evaluate phrasal verb exercises"),
    ("000000001019", "Read Phrasal Verb Exercise", "phrasal-verb-exercise", "read", "Can read phrasal verb exercise history and stats"),
    ("000000001020", "Read Practice Selections", "practice-selection", "read", "Can read selected English practice terms"),
    ("000000001021", "Create Practice Selection", "practice-selection", "create", "Can select English practice terms"),
    ("000000001022", "Delete Practice Selection", "practice-selection", "delete", "Can remove selected English practice terms"),
    ("000000001023", "Create Chat Session", "chat-session", "create", "Can create chat practice sessions"),
    ("000000001024", "Read Chat Session", "chat-session", "read", "Can read chat practice sessions"),
    ("000000001025", "Delete Chat Session", "chat-session", "delete", "Can delete chat practice sessions"),
    ("000000001026", "Create Chat Message", "chat-message", "create", "Can send chat practice messages"),
]

DEUTSCH_PERMISSIONS = [
    ("000000002001", "Read Languages", "language", "read", "Can list supported languages"),
    ("000000002002", "Read Profile", "profile", "read", "Can read the Deutsch learning profile"),
    ("000000002003", "Update Profile", "profile", "update", "Can update the Deutsch learning profile"),
    ("000000002004", "Add Learning Language", "learning-language", "assign", "Can add learning languages"),
    ("000000002005", "Remove Learning Language", "learning-language", "unassign", "Can remove learning languages"),
    ("000000002006", "Read German Nouns", "german-noun", "read", "Can read German noun catalog entries"),
    ("000000002007", "Create German Noun", "german-noun", "create", "Can create custom German nouns"),
    ("000000002008", "Read German Verbs", "german-verb", "read", "Can read German verb catalog entries"),
    ("000000002009", "Create German Verb", "german-verb", "create", "Can create custom German verbs"),
    ("000000002010", "Generate German Noun Exercise", "german-noun-exercise", "generate", "Can generate German noun exercises"),
    ("000000002011", "Evaluate German Noun Exercise", "german-noun-exercise", "evaluate", "Can evaluate German noun exercises"),
    ("000000002012", "Generate German Verb Exercise", "german-verb-exercise", "generate", "Can generate German verb exercises"),
    ("000000002013", "Evaluate German Verb Exercise", "german-verb-exercise", "evaluate", "Can evaluate German verb exercises"),
    ("000000002014", "Read German Noun Selections", "german-noun-selection", "read", "Can read selected German nouns"),
    ("000000002015", "Create German Noun Selection", "german-noun-selection", "create", "Can select German nouns"),
    ("000000002016", "Delete German Noun Selection", "german-noun-selection", "delete", "Can remove selected German nouns"),
    ("000000002017", "Read German Verb Selections", "german-verb-selection", "read", "Can read selected German verbs"),
    ("000000002018", "Create German Verb Selection", "german-verb-selection", "create", "Can select German verbs"),
    ("000000002019", "Delete German Verb Selection", "german-verb-selection", "delete", "Can remove selected German verbs"),
]


def _permission_id(suffix: str) -> uuid.UUID:
    return uuid.UUID(f"c0000000-0000-0000-0000-{suffix}")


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
        sa.column("language_code", sa.String(10)),
        sa.column("module_key", sa.String(50)),
        sa.column("display_order", sa.Integer),
    )
    roles_table = sa.table(
        "roles",
        sa.column("id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("service_id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("name", sa.String(50)),
        sa.column("description", sa.String(200)),
        sa.column("is_active", sa.Boolean),
    )
    permissions_table = sa.table(
        "permissions",
        sa.column("id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("service_id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("name", sa.String(50)),
        sa.column("resource", sa.String(50)),
        sa.column("action", sa.String(30)),
        sa.column("description", sa.String(200)),
    )
    role_permissions_table = sa.table(
        "role_permissions",
        sa.column("id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("role_id", UNIQUEIDENTIFIER(as_uuid=True)),
        sa.column("permission_id", UNIQUEIDENTIFIER(as_uuid=True)),
    )

    op.bulk_insert(
        services_table,
        [
            {
                "id": ENGLISH_SERVICE_ID,
                "name": "english-service",
                "description": "LanguageApp English API - phrasal verbs, prepositions, and chat practice",
                "is_active": True,
                "url": None,
                "port": None,
                "language_code": "en",
                "module_key": "english",
                "display_order": 5,
            },
            {
                "id": DEUTSCH_SERVICE_ID,
                "name": "deutsch-service",
                "description": "LanguageApp Deutsch API - German nouns, verbs, and exercises",
                "is_active": True,
                "url": None,
                "port": None,
                "language_code": "de",
                "module_key": "deutsch",
                "display_order": 5,
            },
        ],
    )

    op.bulk_insert(
        roles_table,
        [
            {
                "id": ENGLISH_USER_ROLE_ID,
                "service_id": ENGLISH_SERVICE_ID,
                "name": "english-user",
                "description": "Can use the English API",
                "is_active": True,
            },
            {
                "id": ENGLISH_ADMIN_ROLE_ID,
                "service_id": ENGLISH_SERVICE_ID,
                "name": "admin",
                "description": "Administrator for the English service",
                "is_active": True,
            },
            {
                "id": DEUTSCH_USER_ROLE_ID,
                "service_id": DEUTSCH_SERVICE_ID,
                "name": "deutsch-user",
                "description": "Can use the Deutsch API",
                "is_active": True,
            },
            {
                "id": DEUTSCH_ADMIN_ROLE_ID,
                "service_id": DEUTSCH_SERVICE_ID,
                "name": "admin",
                "description": "Administrator for the Deutsch service",
                "is_active": True,
            },
        ],
    )

    english_permission_rows = [
        {
            "id": _permission_id(suffix),
            "service_id": ENGLISH_SERVICE_ID,
            "name": name,
            "resource": resource,
            "action": action,
            "description": description,
        }
        for suffix, name, resource, action, description in ENGLISH_PERMISSIONS
    ]
    deutsch_permission_rows = [
        {
            "id": _permission_id(suffix),
            "service_id": DEUTSCH_SERVICE_ID,
            "name": name,
            "resource": resource,
            "action": action,
            "description": description,
        }
        for suffix, name, resource, action, description in DEUTSCH_PERMISSIONS
    ]
    all_permission_rows = english_permission_rows + deutsch_permission_rows
    op.bulk_insert(permissions_table, all_permission_rows)

    op.bulk_insert(
        role_permissions_table,
        [
            *[
                {
                    "id": uuid.uuid4(),
                    "role_id": ENGLISH_USER_ROLE_ID,
                    "permission_id": permission["id"],
                }
                for permission in english_permission_rows
                if permission["action"] not in {"update", "delete"}
                or permission["resource"] in {"profile", "practice-selection", "chat-session"}
            ],
            *[
                {
                    "id": uuid.uuid4(),
                    "role_id": ENGLISH_ADMIN_ROLE_ID,
                    "permission_id": permission["id"],
                }
                for permission in english_permission_rows
            ],
            *[
                {
                    "id": uuid.uuid4(),
                    "role_id": DEUTSCH_USER_ROLE_ID,
                    "permission_id": permission["id"],
                }
                for permission in deutsch_permission_rows
            ],
            *[
                {
                    "id": uuid.uuid4(),
                    "role_id": DEUTSCH_ADMIN_ROLE_ID,
                    "permission_id": permission["id"],
                }
                for permission in deutsch_permission_rows
            ],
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
                {"id": uuid.uuid4(), "user_id": admin_id, "role_id": ENGLISH_USER_ROLE_ID},
                {"id": uuid.uuid4(), "user_id": admin_id, "role_id": ENGLISH_ADMIN_ROLE_ID},
                {"id": uuid.uuid4(), "user_id": admin_id, "role_id": DEUTSCH_USER_ROLE_ID},
                {"id": uuid.uuid4(), "user_id": admin_id, "role_id": DEUTSCH_ADMIN_ROLE_ID},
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
                {"id": uuid.uuid4(), "user_id": admin_id, "service_id": ENGLISH_SERVICE_ID},
                {"id": uuid.uuid4(), "user_id": admin_id, "service_id": DEUTSCH_SERVICE_ID},
            ],
        )


def downgrade() -> None:
    service_ids = [str(ENGLISH_SERVICE_ID), str(DEUTSCH_SERVICE_ID)]
    role_ids = [
        str(ENGLISH_USER_ROLE_ID),
        str(ENGLISH_ADMIN_ROLE_ID),
        str(DEUTSCH_USER_ROLE_ID),
        str(DEUTSCH_ADMIN_ROLE_ID),
    ]
    permission_ids = [
        str(_permission_id(suffix))
        for suffix, *_ in [*ENGLISH_PERMISSIONS, *DEUTSCH_PERMISSIONS]
    ]

    svc_in = ", ".join(f"'{service_id}'" for service_id in service_ids)
    role_in = ", ".join(f"'{role_id}'" for role_id in role_ids)
    permission_in = ", ".join(f"'{permission_id}'" for permission_id in permission_ids)

    op.execute(sa.text(f"DELETE FROM user_roles WHERE role_id IN ({role_in})"))
    op.execute(sa.text(f"DELETE FROM user_services WHERE service_id IN ({svc_in})"))
    op.execute(
        sa.text(
            f"DELETE FROM role_permissions WHERE role_id IN ({role_in}) OR permission_id IN ({permission_in})"
        )
    )
    op.execute(sa.text(f"DELETE FROM permissions WHERE id IN ({permission_in})"))
    op.execute(sa.text(f"DELETE FROM roles WHERE id IN ({role_in})"))
    op.execute(sa.text(f"DELETE FROM services WHERE id IN ({svc_in})"))
