"""initial

Revision ID: 0001_initial
Revises:
Create Date: 2026-04-11
"""

from alembic import op
import sqlalchemy as sa

revision = '0001_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table('users',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('first_name', sa.String(120), nullable=False),
        sa.Column('last_name', sa.String(120), nullable=False),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('phone', sa.String(32), nullable=False, unique=True),
        sa.Column('hashed_password', sa.String(255), nullable=False),
        sa.Column('role', sa.Enum('user','manager','admin', name='userrole'), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column('created_at', sa.DateTime(timezone=True)),
        sa.Column('updated_at', sa.DateTime(timezone=True)),
    )
    op.create_index('ix_users_email', 'users', ['email'])
    op.create_index('ix_users_phone', 'users', ['phone'])

    op.create_table('tours',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('title', sa.String(255), nullable=False), sa.Column('slug', sa.String(255), nullable=False, unique=True),
        sa.Column('short_description', sa.String(500), nullable=False), sa.Column('full_description', sa.Text(), nullable=False),
        sa.Column('country', sa.String(120), nullable=False), sa.Column('city', sa.String(120), nullable=False),
        sa.Column('category', sa.Enum('beach','excursion','adventure','family','premium','pilgrimage','wellness','business', name='tourcategory'), nullable=False),
        sa.Column('tour_type', sa.Enum('local','international', name='tourtype'), nullable=False),
        sa.Column('duration_days', sa.Integer(), nullable=False), sa.Column('price', sa.Numeric(10,2), nullable=False),
        sa.Column('old_price', sa.Numeric(10,2), nullable=True), sa.Column('currency', sa.String(8), nullable=False),
        sa.Column('seats_total', sa.Integer(), nullable=False), sa.Column('seats_available', sa.Integer(), nullable=False),
        sa.Column('departure_date', sa.Date(), nullable=False), sa.Column('return_date', sa.Date(), nullable=False),
        sa.Column('hotel_name', sa.String(255), nullable=False), sa.Column('hotel_stars', sa.Integer(), nullable=False), sa.Column('meal_type', sa.String(50), nullable=False),
        sa.Column('transfer_included', sa.Boolean(), nullable=False, server_default=sa.false()), sa.Column('visa_required', sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column('rating_avg', sa.Numeric(3,2), nullable=False, server_default='0'), sa.Column('cover_image', sa.String(500), nullable=False), sa.Column('is_active', sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column('created_at', sa.DateTime(timezone=True)), sa.Column('updated_at', sa.DateTime(timezone=True)),
    )

    op.create_table('bookings',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.Integer(), sa.ForeignKey('users.id', ondelete='CASCADE'), nullable=False),
        sa.Column('tour_id', sa.Integer(), sa.ForeignKey('tours.id', ondelete='CASCADE'), nullable=False),
        sa.Column('persons_count', sa.Integer(), nullable=False), sa.Column('total_price', sa.Numeric(10,2), nullable=False),
        sa.Column('status', sa.Enum('pending','confirmed','cancelled','completed', name='bookingstatus'), nullable=False),
        sa.Column('payment_status', sa.Enum('unpaid','paid','refunded', name='paymentstatus'), nullable=False),
        sa.Column('manager_comment', sa.String(500), nullable=True), sa.Column('created_at', sa.DateTime(timezone=True)), sa.Column('updated_at', sa.DateTime(timezone=True)),
    )

    op.create_table('reviews',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.Integer(), sa.ForeignKey('users.id', ondelete='CASCADE'), nullable=False),
        sa.Column('tour_id', sa.Integer(), sa.ForeignKey('tours.id', ondelete='CASCADE'), nullable=False),
        sa.Column('rating', sa.Integer(), nullable=False), sa.Column('text', sa.Text(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True)), sa.Column('updated_at', sa.DateTime(timezone=True)),
        sa.UniqueConstraint('user_id','tour_id', name='uq_review_user_tour')
    )

    op.create_table('favorites',
        sa.Column('user_id', sa.Integer(), sa.ForeignKey('users.id', ondelete='CASCADE'), primary_key=True),
        sa.Column('tour_id', sa.Integer(), sa.ForeignKey('tours.id', ondelete='CASCADE'), primary_key=True),
        sa.Column('created_at', sa.DateTime(timezone=True)),
    )

    op.create_table('payments',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('booking_id', sa.Integer(), sa.ForeignKey('bookings.id', ondelete='CASCADE'), nullable=False, unique=True),
        sa.Column('amount', sa.Numeric(10,2), nullable=False),
        sa.Column('provider', sa.Enum('mock', name='paymentprovider'), nullable=False),
        sa.Column('status', sa.Enum('initiated','success','failed', name='paymentrecordstatus'), nullable=False),
        sa.Column('transaction_ref', sa.String(120), nullable=False, unique=True),
        sa.Column('created_at', sa.DateTime(timezone=True)), sa.Column('updated_at', sa.DateTime(timezone=True)),
    )


def downgrade() -> None:
    op.drop_table('payments')
    op.drop_table('favorites')
    op.drop_table('reviews')
    op.drop_table('bookings')
    op.drop_table('tours')
    op.drop_table('users')
