"""ajustes na tabela atletas, ids de categoria e centro de treinamento

Revision ID: f32e34a2e9b3
Revises: 1b45b494da5e
Create Date: 2025-11-28 08:01:31.179952

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f32e34a2e9b3'
down_revision: Union[str, Sequence[str], None] = '1b45b494da5e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
