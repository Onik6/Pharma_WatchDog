"""add content colunm to post table

Revision ID: 2a23018efcf7
Revises: e7ad3c800653
Create Date: 2026-05-30 09:32:42.997315

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2a23018efcf7'
down_revision: Union[str, Sequence[str], None] = 'e7ad3c800653'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
