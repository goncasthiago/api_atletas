"""ajustes na tabela atletas

Revision ID: f48655fbdb27
Revises: cb43eb693a5b
Create Date: 2025-11-28 07:42:52.659389

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f48655fbdb27'
down_revision: Union[str, Sequence[str], None] = 'cb43eb693a5b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
