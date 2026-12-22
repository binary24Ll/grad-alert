"""archive old tracking values and convert target value

Revision ID: 0788359b6a46
Revises: 2a23aa887646
Create Date: 2026-12-21 10:45:55.119590

"""

"""archive old tracking values and convert target value"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



revision: str = "0788359b6a46"
down_revision: Union[str, Sequence[str], None] = "2a23aa887646"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    
    op.create_table(
        "tracking_archive",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("target_url", sa.String(500), nullable=False),
        sa.Column("condition_type", sa.String(50), nullable=False),
        sa.Column("target_value", sa.String(255), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("css_selector", sa.String(300), nullable=True),
    )


    op.execute("""
        INSERT INTO tracking_archive (
            id,
            user_id,
            target_url,
            condition_type,
            target_value,
            is_active,
            css_selector
        )
        SELECT
            id,
            user_id,
            target_url,
            condition_type,
            target_value,
            is_active,
            css_selector
        FROM tracking
    """)

    
    op.execute("DELETE FROM tracking")

    
    op.alter_column(
        "tracking",
        "target_value",
        existing_type=sa.String(255),
        type_=sa.Numeric(12, 2),
        existing_nullable=False,
        postgresql_using="target_value::numeric(12, 2)",
    )


def downgrade() -> None:
    
    op.alter_column(
        "tracking",
        "target_value",
        existing_type=sa.Numeric(12, 2),
        type_=sa.String(255),
        existing_nullable=False,
        postgresql_using="target_value::varchar(255)",
    )

    
    op.execute("""
        INSERT INTO tracking (
            id,
            user_id,
            target_url,
            condition_type,
            target_value,
            is_active,
            css_selector
        )
        SELECT
            id,
            user_id,
            target_url,
            condition_type,
            target_value,
            is_active,
            css_selector
        FROM tracking_archive
        ON CONFLICT (id) DO NOTHING
    """)

    op.drop_table("tracking_archive")