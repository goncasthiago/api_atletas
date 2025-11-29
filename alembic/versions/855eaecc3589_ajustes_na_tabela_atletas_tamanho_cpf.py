"""ajustes na tabela atletas, tamanho cpf

Revision ID: 855eaecc3589
Revises: f32e34a2e9b3
Create Date: 2025-11-28 08:04:34.040193

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '855eaecc3589'
down_revision: Union[str, Sequence[str], None] = 'f32e34a2e9b3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
