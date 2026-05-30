"""add last few colums to posts table

Revision ID: ff652ac118fb
Revises: 6315256b4f65
Create Date: 2026-05-30 11:24:16.176439

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ff652ac118fb'
down_revision: Union[str, Sequence[str], None] = '6315256b4f65'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('published', 
                                     sa.Boolean(), 
                                     nullable= False, 
                                     server_default='TRUE'),)
    
    op.add_column('posts', sa.Column('created_at', 
                                     sa.TIMESTAMP(timezone = True),
                                     server_default= sa.text('now()'), 
                                     nullable = False),)

    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'published')
    op.drop_column('posts', 'created_at')
    pass
