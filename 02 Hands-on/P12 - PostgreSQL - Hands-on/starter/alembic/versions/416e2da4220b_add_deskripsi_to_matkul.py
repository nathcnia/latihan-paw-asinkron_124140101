
"""add deskripsi to matkul

Revision ID: 416e2da4220b
Revises: 5d880862000c
Create Date: 2026-12-07 21:19:28.833198

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '416e2da4220b'
down_revision: Union[str, Sequence[str], None] = '5d880862000c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "matkul",
        sa.Column("deskripsi", sa.Text(), nullable=True)
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("matkul", "deskripsi")
