"""Update german-nouns-service and role descriptions.

Revision ID: 20260525_0005
Revises: 20260519_0004
Create Date: 2026-05-25

Updates the description of ``german-nouns-service`` and its two roles to more
descriptive strings introduced when the nouns service was split into its own
migration.
"""
from __future__ import annotations

import uuid
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "20260525_0005"
down_revision: Union[str, Sequence[str], None] = "20260519_0004"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

GERMAN_NOUNS_SERVICE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000001")
GERMAN_NOUNS_USER_ROLE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000011")
GERMAN_NOUNS_ADMIN_ROLE_ID = uuid.UUID("c0000004-0000-0000-0000-000000000012")

NEW_SVC_DESC = "LanguageApp German Nouns API — practice articles, singular and plural forms"
OLD_SVC_DESC = "LanguageApp German nouns practice API"
NEW_USER_DESC = "Can use the German Nouns API"
OLD_USER_DESC = "Can use the German nouns practice API"
NEW_ADMIN_DESC = "Administrator for German Nouns service"
OLD_ADMIN_DESC = "Catalog administrator for German nouns service"


def upgrade() -> None:
    conn = op.get_bind()
    conn.execute(
        sa.text("UPDATE services SET description = :d WHERE id = :id"),
        {"d": NEW_SVC_DESC, "id": str(GERMAN_NOUNS_SERVICE_ID)},
    )
    conn.execute(
        sa.text("UPDATE roles SET description = :d WHERE id = :id"),
        {"d": NEW_USER_DESC, "id": str(GERMAN_NOUNS_USER_ROLE_ID)},
    )
    conn.execute(
        sa.text("UPDATE roles SET description = :d WHERE id = :id"),
        {"d": NEW_ADMIN_DESC, "id": str(GERMAN_NOUNS_ADMIN_ROLE_ID)},
    )


def downgrade() -> None:
    conn = op.get_bind()
    conn.execute(
        sa.text("UPDATE services SET description = :d WHERE id = :id"),
        {"d": OLD_SVC_DESC, "id": str(GERMAN_NOUNS_SERVICE_ID)},
    )
    conn.execute(
        sa.text("UPDATE roles SET description = :d WHERE id = :id"),
        {"d": OLD_USER_DESC, "id": str(GERMAN_NOUNS_USER_ROLE_ID)},
    )
    conn.execute(
        sa.text("UPDATE roles SET description = :d WHERE id = :id"),
        {"d": OLD_ADMIN_DESC, "id": str(GERMAN_NOUNS_ADMIN_ROLE_ID)},
    )
