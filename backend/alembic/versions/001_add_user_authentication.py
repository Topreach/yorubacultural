"""Add user authentication and progress tracking

Revision ID: 001_add_user_authentication
Revises: 
Create Date: 2024-03-02 14:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers
revision = '001_add_user_authentication'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    """Create user authentication and progress tracking tables"""
    
    # Create users table with UUID primary key
    op.create_table(
        'users',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('username', sa.String(length=50), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=False),
        sa.Column('password_hash', sa.String(length=255), nullable=False),
        sa.Column('cultural_level', sa.String(length=20), nullable=True, default='beginner'),
        sa.Column('preferences', sa.JSON(), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=True, default=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('username'),
        sa.UniqueConstraint('email')
    )
    
    # Create user_progress table
    op.create_table(
        'user_progress',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('content_type', sa.String(length=50), nullable=True),
        sa.Column('content_id', sa.String(length=50), nullable=True),
        sa.Column('completed_at', sa.DateTime(), nullable=True),
        sa.Column('time_spent', sa.Integer(), nullable=True, default=0),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE')
    )
    
    # Create saved_odu table
    op.create_table(
        'saved_odu',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('odu_id', sa.String(length=20), nullable=False),
        sa.Column('saved_at', sa.DateTime(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('category', sa.String(length=50), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE')
    )
    
    # Create achievements table
    op.create_table(
        'achievements',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('badge_type', sa.String(length=50), nullable=True),
        sa.Column('earned_at', sa.DateTime(), nullable=True),
        sa.Column('icon_url', sa.String(length=255), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE')
    )
    
    # Create community_contributions table
    op.create_table(
        'community_contributions',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('contribution_type', sa.String(length=50), nullable=True),
        sa.Column('content_id', sa.String(length=50), nullable=True),
        sa.Column('contribution_text', sa.Text(), nullable=False),
        sa.Column('status', sa.String(length=20), nullable=True, default='pending'),
        sa.Column('submitted_at', sa.DateTime(), nullable=True),
        sa.Column('reviewed_at', sa.DateTime(), nullable=True),
        sa.Column('reviewer_notes', sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE')
    )
    
    # Create indexes for better performance
    op.create_index('idx_users_username', 'users', ['username'])
    op.create_index('idx_users_email', 'users', ['email'])
    op.create_index('idx_users_cultural_level', 'users', ['cultural_level'])
    op.create_index('idx_user_progress_user_id', 'user_progress', ['user_id'])
    op.create_index('idx_user_progress_content', 'user_progress', ['content_type', 'content_id'])
    op.create_index('idx_saved_odu_user_id', 'saved_odu', ['user_id'])
    op.create_index('idx_achievements_user_id', 'achievements', ['user_id'])
    op.create_index('idx_contributions_user_id', 'community_contributions', ['user_id'])
    op.create_index('idx_contributions_status', 'community_contributions', ['status'])


def downgrade():
    """Remove user authentication and progress tracking tables"""
    
    # Drop indexes first
    op.drop_index('idx_contributions_status', table_name='community_contributions')
    op.drop_index('idx_contributions_user_id', table_name='community_contributions')
    op.drop_index('idx_achievements_user_id', table_name='achievements')
    op.drop_index('idx_saved_odu_user_id', table_name='saved_odu')
    op.drop_index('idx_user_progress_content', table_name='user_progress')
    op.drop_index('idx_user_progress_user_id', table_name='user_progress')
    op.drop_index('idx_users_cultural_level', table_name='users')
    op.drop_index('idx_users_email', table_name='users')
    op.drop_index('idx_users_username', table_name='users')
    
    # Drop tables in reverse order of creation
    op.drop_table('community_contributions')
    op.drop_table('achievements')
    op.drop_table('saved_odu')
    op.drop_table('user_progress')
    op.drop_table('users')
