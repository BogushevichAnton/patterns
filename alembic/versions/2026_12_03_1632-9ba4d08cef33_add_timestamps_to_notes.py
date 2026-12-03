"""add timestamps to notes.

Revision ID: 9ba4d08cef33
Revises: ef6a0fcfa5a2
Create Date: 2026-12-03 16:32:26.793310

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "9ba4d08cef33"
down_revision: str | Sequence[str] | None = "ef6a0fcfa5a2"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "note",
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
    )
    op.add_column(
        "note",
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("note", "updated_at")
    op.drop_column("note", "created_at")
