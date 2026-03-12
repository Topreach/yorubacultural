"""Add Odù Insight symbolic guidance system

Revision ID: 002_add_odu_insight
Revises: 001_add_user_authentication
Create Date: 2024-03-02 15:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers
revision = '002_add_odu_insight'
down_revision = '001_add_user_authentication'
branch_labels = None
depends_on = None


def upgrade():
    """Create Odù Insight symbolic guidance system tables"""
    
    # Create odu_insights table
    op.create_table(
        'odu_insights',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('name_yoruba', sa.String(length=50), nullable=False),
        sa.Column('name_english', sa.String(length=50), nullable=False),
        sa.Column('number', sa.Integer(), nullable=False),
        sa.Column('core_theme', sa.String(length=100), nullable=False),
        sa.Column('category_tags', sa.JSON(), nullable=False),
        sa.Column('narrative', sa.Text(), nullable=False),
        sa.Column('ethical_focus', sa.Text(), nullable=False),
        sa.Column('psychology_focus', sa.Text(), nullable=False),
        sa.Column('cultural_context', sa.Text(), nullable=False),
        sa.Column('binary_pattern', sa.String(length=16), nullable=False),
        sa.Column('element', sa.String(length=20), nullable=False),
        sa.Column('direction', sa.String(length=20), nullable=False),
        sa.Column('color', sa.String(length=20), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create user_guidance_sessions table
    op.create_table(
        'user_guidance_sessions',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('session_date', sa.DateTime(), nullable=True),
        sa.Column('category', sa.String(length=50), nullable=False),
        sa.Column('emotional_state', sa.String(length=50), nullable=True),
        sa.Column('selected_odu_id', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('user_description', sa.Text(), nullable=True),
        sa.Column('completed_at', sa.DateTime(), nullable=True),
        sa.Column('reflection_rating', sa.Integer(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['selected_odu_id'], ['odu_insights.id'], ondelete='SET NULL')
    )
    
    # Create pattern_recurrences table
    op.create_table(
        'pattern_recurrences',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('theme_category', sa.String(length=50), nullable=False),
        sa.Column('occurrence_count', sa.Integer(), nullable=True, default=1),
        sa.Column('last_occurrence', sa.DateTime(), nullable=True),
        sa.Column('learning_suggestion', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE')
    )
    
    # Create practitioner_directory table
    op.create_table(
        'practitioner_directory',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('title', sa.String(length=100), nullable=True),
        sa.Column('specialization', sa.String(length=100), nullable=True),
        sa.Column('location', sa.String(length=200), nullable=True),
        sa.Column('contact_method', sa.String(length=100), nullable=True),
        sa.Column('contact_info', sa.String(length=255), nullable=True),
        sa.Column('verification_status', sa.String(length=20), nullable=True, default='pending'),
        sa.Column('verification_notes', sa.Text(), nullable=True),
        sa.Column('years_experience', sa.Integer(), nullable=True),
        sa.Column('cultural_lineage', sa.String(length=200), nullable=True),
        sa.Column('languages_spoken', sa.JSON(), nullable=True),
        sa.Column('bio', sa.Text(), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=True, default=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create indexes for performance
    op.create_index('idx_odu_insights_number', 'odu_insights', ['number'])
    op.create_index('idx_odu_insights_theme', 'odu_insights', ['core_theme'])
    op.create_index('idx_odu_insights_element', 'odu_insights', ['element'])
    op.create_index('idx_guidance_sessions_user', 'user_guidance_sessions', ['user_id'])
    op.create_index('idx_guidance_sessions_category', 'user_guidance_sessions', ['category'])
    op.create_index('idx_guidance_sessions_date', 'user_guidance_sessions', ['session_date'])
    op.create_index('idx_pattern_recurrences_user', 'pattern_recurrences', ['user_id'])
    op.create_index('idx_pattern_recurrences_theme', 'pattern_recurrences', ['theme_category'])
    op.create_index('idx_practitioners_status', 'practitioner_directory', ['verification_status'])
    op.create_index('idx_practitioners_specialization', 'practitioner_directory', ['specialization'])


def downgrade():
    """Remove Odù Insight symbolic guidance system tables"""
    
    # Drop indexes first
    op.drop_index('idx_practitioners_specialization', table_name='practitioner_directory')
    op.drop_index('idx_practitioners_status', table_name='practitioner_directory')
    op.drop_index('idx_pattern_recurrences_theme', table_name='pattern_recurrences')
    op.drop_index('idx_pattern_recurrences_user', table_name='pattern_recurrences')
    op.drop_index('idx_guidance_sessions_date', table_name='user_guidance_sessions')
    op.drop_index('idx_guidance_sessions_category', table_name='user_guidance_sessions')
    op.drop_index('idx_guidance_sessions_user', table_name='user_guidance_sessions')
    op.drop_index('idx_odu_insights_element', table_name='odu_insights')
    op.drop_index('idx_odu_insights_theme', table_name='odu_insights')
    op.drop_index('idx_odu_insights_number', table_name='odu_insights')
    
    # Drop tables in reverse order of creation
    op.drop_table('practitioner_directory')
    op.drop_table('pattern_recurrences')
    op.drop_table('user_guidance_sessions')
    op.drop_table('odu_insights')
