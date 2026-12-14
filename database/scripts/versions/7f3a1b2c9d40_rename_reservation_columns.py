"""rename reservation columns

Revision ID: 7f3a1b2c9d40
Revises: 30c3343863cc
Create Date: 2026-12-12 12:00:00.000000

"""

from collections.abc import Sequence

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "7f3a1b2c9d40"
down_revision: str | Sequence[str] | None = "30c3343863cc"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column("reservation", "userId", new_column_name="user_id")
    op.alter_column("reservation", "equipmentId", new_column_name="equipment_id")
    op.alter_column("reservation", "durationId", new_column_name="duration")
    op.alter_column("reservation", "startTime", new_column_name="start_time")
    op.execute('ALTER INDEX "ix_reservation_userId" RENAME TO "ix_reservation_user_id"')
    op.create_check_constraint("ck_reservation_quantity", "reservation", "quantity > 0")
    op.create_index(
        op.f("ix_reservation_equipment_id"),
        "reservation",
        ["equipment_id"],
        unique=False,
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f("ix_reservation_equipment_id"), table_name="reservation")
    op.drop_constraint("ck_reservation_quantity", "reservation", type_="check")
    op.execute('ALTER INDEX "ix_reservation_user_id" RENAME TO "ix_reservation_userId"')
    op.alter_column("reservation", "user_id", new_column_name="userId")
    op.alter_column("reservation", "equipment_id", new_column_name="equipmentId")
    op.alter_column("reservation", "duration", new_column_name="durationId")
    op.alter_column("reservation", "start_time", new_column_name="startTime")
