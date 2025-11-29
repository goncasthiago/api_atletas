"""ajustes na tabela atletas, campo CPF

Revision ID: 1b45b494da5e
Revises: f48655fbdb27
Create Date: 2025-11-28 07:50:59.001438

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1b45b494da5e'
down_revision: Union[str, Sequence[str], None] = 'f48655fbdb27'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
