"""debug

Revision ID: 85f68c712786
Revises: 8f54e7565528
Create Date: 2025-12-19 23:09:49.227303

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '85f68c712786'
down_revision: Union[str, Sequence[str], None] = '8f54e7565528'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Устанавливаем значение по умолчанию в базе данных
    op.alter_column('users', 'role',
                    server_default='traine',
                    existing_type=sa.String(),
                    existing_nullable=False)
    
    # Обновляем существующие записи, где role пустая или NULL
    op.execute("UPDATE users SET role = 'traine' WHERE role IS NULL OR role = ''")


def downgrade() -> None:
    # Удаляем значение по умолчанию
    op.alter_column('users', 'role',
                    server_default=None,
                    existing_type=sa.String(),
                    existing_nullable=False)
