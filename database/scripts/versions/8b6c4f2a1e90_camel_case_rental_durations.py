"""camel case rental durations

Revision ID: 8b6c4f2a1e90
Revises: 7f3a1b2c9d40
Create Date: 2026-12-12 12:30:00.000000

"""

from collections.abc import Sequence

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "8b6c4f2a1e90"
down_revision: str | Sequence[str] | None = "7f3a1b2c9d40"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

DURATIONS = "'hour', 'twoHours', 'fullDay'"
OLD_DURATIONS = "'hour', 'two-hours', 'full-day'"


def upgrade() -> None:
    """Upgrade schema."""
    op.drop_constraint("ck_reservation_duration", "reservation", type_="check")
    op.execute(
        "UPDATE reservation SET duration = 'twoHours' WHERE duration = 'two-hours'"
    )
    op.execute(
        "UPDATE reservation SET duration = 'fullDay' WHERE duration = 'full-day'"
    )
    op.create_check_constraint(
        "ck_reservation_duration", "reservation", f"duration IN ({DURATIONS})"
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint("ck_reservation_duration", "reservation", type_="check")
    op.execute(
        "UPDATE reservation SET duration = 'two-hours' WHERE duration = 'twoHours'"
    )
    op.execute(
        "UPDATE reservation SET duration = 'full-day' WHERE duration = 'fullDay'"
    )
    op.create_check_constraint(
        "ck_reservation_duration", "reservation", f"duration IN ({OLD_DURATIONS})"
    )
