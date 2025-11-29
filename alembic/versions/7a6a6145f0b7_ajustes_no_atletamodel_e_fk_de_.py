"""Recriação completa da tabela categorias e ajustes no AtletaModel

Revision ID: 7a6a6145f0b7
Revises: 855eaecc3589
Create Date: 2025-11-28 08:09:03.667022
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

# revision identifiers
revision: str = '7a6a6145f0b7'
down_revision: Union[str, Sequence[str], None] = '855eaecc3589'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    # ------------------------------------------------------------------
    # 1) RECRIAR COMPLETAMENTE A TABELA CATEGORIAS
    # ------------------------------------------------------------------

    # Apaga a tabela categorias atual
    op.drop_table("categorias")

    # Recria a tabela categorias com a estrutura correta
    op.create_table(
        "categorias",
        sa.Column("id", sa.UUID(), primary_key=True, nullable=False),
        sa.Column("nome", sa.String(length=20), unique=True, nullable=False),
        sa.Column("descricao", sa.String(length=100), nullable=True)
    )

    # ------------------------------------------------------------------
    # 2) ALTERAÇÕES NA TABELA ATLETAS
    # ------------------------------------------------------------------

    op.add_column('atletas', sa.Column('cpf', sa.String(length=12), nullable=False))
    op.add_column('atletas', sa.Column('sexo', sa.String(length=1), nullable=False))
    op.add_column('atletas', sa.Column('creation_date', sa.DateTime(), nullable=False))
    op.add_column('atletas', sa.Column('categorias_id', sa.UUID(), nullable=False))

    op.alter_column(
        'atletas',
        'nome',
        existing_type=sa.VARCHAR(length=20),
        type_=sa.String(length=50),
        existing_nullable=False
    )

    op.create_unique_constraint("uq_atletas_cpf", 'atletas', ['cpf'])

    # Criar FK agora que categorias foi recriada corretamente
    op.create_foreign_key(
        "fk_atletas_categorias",
        'atletas',
        'categorias',
        ['categorias_id'],
        ['id']
    )


def downgrade() -> None:
    """Downgrade schema."""

    # ------------------------------------------------------------------
    # 1) Restaurar estado anterior da tabela categorias
    # ------------------------------------------------------------------

    op.drop_constraint("fk_atletas_categorias", 'atletas', type_='foreignkey')
    op.drop_constraint("uq_atletas_cpf", 'atletas', type_='unique')

    op.drop_column('atletas', 'categorias_id')
    op.drop_column('atletas', 'creation_date')
    op.drop_column('atletas', 'sexo')
    op.drop_column('atletas', 'cpf')

    # Voltar a tabela categorias antiga
    op.drop_table("categorias")

    op.create_table(
        "categorias",
        sa.Column("pk_id", sa.INTEGER(), autoincrement=True, primary_key=True),
        sa.Column("nome", sa.VARCHAR(length=20), nullable=False),
        sa.Column("descricao", sa.VARCHAR(length=100), nullable=True),
    )
