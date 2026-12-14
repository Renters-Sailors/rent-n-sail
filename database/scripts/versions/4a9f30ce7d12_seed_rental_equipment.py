"""Seed rental equipment.

Revision ID: 4a9f30ce7d12
Revises: 5c87747ecb14
Create Date: 2026-11-17 22:55:24.835000

"""

from collections.abc import Sequence
from pathlib import Path

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "4a9f30ce7d12"
down_revision: str | Sequence[str] | None = "5c87747ecb14"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    seed = Path(__file__).parent / "sql" / "rental_equipment.sql"
    op.execute(seed.read_text(encoding="utf-8"))
    # Explicit IDs do not advance PostgreSQL's serial sequence.
    op.execute(
        "SELECT setval(pg_get_serial_sequence('public.rental_equipment', 'id'), "
        "(SELECT MAX(id) FROM public.rental_equipment))"
    )


def downgrade() -> None:
    """Downgrade schema."""
    # Seeded rows may have been modified or referenced; do not delete user data.
