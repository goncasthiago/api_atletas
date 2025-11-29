"""ajustes na tabela categorias

Revision ID: cb43eb693a5b
Revises: b570268a8371
Create Date: 2025-11-28 07:39:41.369463

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cb43eb693a5b'
down_revision: Union[str, Sequence[str], None] = 'b570268a8371'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
