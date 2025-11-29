"""ajustes nos models

Revision ID: b570268a8371
Revises: 31b3c23138b3
Create Date: 2025-11-28 07:26:57.781318
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = 'b570268a8371'
down_revision: Union[str, Sequence[str], None] = '31b3c23138b3'
branch_labels = None
depends_on = None


def upgrade():
    # APAGA AS FKs PARA PODER RECRIAR
    op.drop_constraint('atletas_centros_treinamento_id_fkey', 'atletas', type_='foreignkey')

    # APAGA AS TABELAS (SE OS DADOS PODEM SER PERDIDOS)
    op.drop_table('atletas')
    op.drop_table('centros_treinamento')

    # RECRIA Tabela centros_treinamento com UUID
    op.create_table(
        'centros_treinamento',
        sa.Column('id', sa.UUID(), primary_key=True, nullable=False),
        sa.Column('nome', sa.String(20), nullable=False, unique=True),
        sa.Column('proprietario', sa.String(60), nullable=False),
        sa.Column('endereco', sa.String(30), nullable=False)
    )

    # RECRIA Tabela atletas com FK UUID
    op.create_table(
        'atletas',
        sa.Column('id', sa.UUID(), primary_key=True, nullable=False),
        sa.Column('nome', sa.String(20), nullable=False),
        sa.Column('idade', sa.Integer(), nullable=False),
        sa.Column('peso', sa.Float(), nullable=False),
        sa.Column('altura', sa.Float(), nullable=False),
        sa.Column('centros_treinamento_id', sa.UUID(), sa.ForeignKey('centros_treinamento.id'), nullable=False)
    )


def downgrade():
    # REVERTER: dropa tabelas e recria antigas com INTEGER

    op.drop_table('atletas')
    op.drop_table('centros_treinamento')

    op.create_table(
        'centros_treinamento',
        sa.Column('pk_id', sa.INTEGER(), primary_key=True),
        sa.Column('nome', sa.String(20), nullable=False, unique=True),
        sa.Column('proprietario', sa.String(60), nullable=False),
        sa.Column('endereco', sa.String(30), nullable=False),
    )

    op.create_table(
        'atletas',
        sa.Column('id', sa.INTEGER(), primary_key=True),
        sa.Column('nome', sa.String(20), nullable=False),
        sa.Column('idade', sa.Integer(), nullable=False),
        sa.Column('peso', sa.Float(), nullable=False),
        sa.Column('altura', sa.Float(), nullable=False),
        sa.Column('centros_treinamento_id', sa.INTEGER(), sa.ForeignKey('centros_treinamento.pk_id'), nullable=False)
    )
