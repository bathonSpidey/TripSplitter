"""add trip dates

Revision ID: fcf90265b6fe
Revises: 5132c863f3fd
Create Date: 2026-12-31 14:07:46.012922

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fcf90265b6fe'
down_revision: Union[str, Sequence[str], None] = '5132c863f3fd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # 1. add the columns, empty for now
    with op.batch_alter_table("trips") as batch_op:
        batch_op.add_column(sa.Column("start", sa.Text(), nullable=True))
        batch_op.add_column(sa.Column("days", sa.Integer(), nullable=True))

    # 2. fill in what we know about the trips we already have
    op.execute("UPDATE trips SET start = '2026-06-12', days = 4 WHERE id = 1")  # Prague
    op.execute("UPDATE trips SET start = '2027-03-02', days = 7 WHERE id = 2")  # Zurich

    # 3. from now on, every trip must have them
    with op.batch_alter_table("trips", table_kwargs={"sqlite_strict": True}) as batch_op:
        batch_op.alter_column("start", existing_type=sa.Text(), nullable=False)
        batch_op.alter_column("days", existing_type=sa.Integer(), nullable=False)


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table("trips", table_kwargs={"sqlite_strict": True}) as batch_op:
        batch_op.drop_column("days")
        batch_op.drop_column("start")
