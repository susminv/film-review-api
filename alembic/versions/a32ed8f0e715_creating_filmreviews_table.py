"""Creating FilmReviews table.

Revision ID: a32ed8f0e715
Revises: 
Create Date: 2026-05-31 18:20:56.132080

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a32ed8f0e715'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'film_reviews',
        sa.Column('film_review_id', sa.Integer(), primary_key=True, autoincrement=True, comment="Unique identifier for each film review"),
        sa.Column('film_id', sa.Integer(), nullable=False, comment="Identifier for the film being reviewed"),
        sa.Column('customer_id', sa.Integer(), nullable=False, comment="Identifier for the customer who wrote the review"),
        sa.Column('review', sa.String(length=1000), nullable=True, comment="Text of the film review"),
        sa.Column('rating', sa.Numeric(2,1), nullable=False, comment="Rating given to the film by the customer"),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False, comment="Timestamp when the review was created"),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False, comment="Timestamp when the review was last updated"),
        sa.Column('attachment_filename', sa.String(length=255), nullable=True, comment="Filename of any attachment associated with the review"),
        sa.CheckConstraint('rating >= 0 AND rating <= 5 AND MOD((rating * 10)::Integer,5) = 0', name='chk_rating_range'),
        sa.ForeignKeyConstraint(['film_id'], ['film.film_id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['customer_id'], ['customer.customer_id'], ondelete='CASCADE'),
    )
    op.create_index('idx_film_id', 'film_reviews', ['film_id'])
    op.create_index('idx_customer_id', 'film_reviews', ['customer_id'])


def downgrade() -> None:
    op.drop_index('idx_customer_id', table_name='film_reviews')
    op.drop_index('idx_film_id', table_name='film_reviews')
    op.drop_table('film_reviews')
