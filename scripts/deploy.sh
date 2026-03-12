#!/bin/bash

# Yoruba Cultural Platform Production Deployment Script
# This script automates the deployment process for production

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if required environment variables are set
check_env_vars() {
    log_info "Checking environment variables..."
    
    required_vars=(
        "DATABASE_URL"
        "JWT_SECRET"
        "API_URL"
        "REDIS_URL"
    )
    
    missing_vars=()
    
    for var in "${required_vars[@]}"; do
        if [[ -z "${!var}" ]]; then
            missing_vars+=("$var")
        fi
    done
    
    if [[ ${#missing_vars[@]} -gt 0 ]]; then
        log_error "Missing required environment variables: ${missing_vars[*]}"
        log_error "Please set these variables in your .env file"
        exit 1
    fi
    
    log_info "All required environment variables are set"
}

# Backup current deployment
backup_current() {
    log_info "Creating backup of current deployment..."
    
    BACKUP_DIR="./backups/$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$BACKUP_DIR"
    
    # Backup database
    if docker ps | grep -q postgres; then
        docker exec postgres pg_dump -U "${DB_USER}" "${DB_NAME}" > "$BACKUP_DIR/database.sql"
        log_info "Database backed up"
    fi
    
    # Backup uploads
    if [[ -d "./uploads" ]]; then
        cp -r ./uploads "$BACKUP_DIR/"
        log_info "Uploads backed up"
    fi
    
    log_info "Backup completed: $BACKUP_DIR"
}

# Run database migrations
run_migrations() {
    log_info "Running database migrations..."
    
    cd backend
    docker-compose -f docker-compose.production.yml exec backend alembic upgrade head
    
    if [[ $? -eq 0 ]]; then
        log_info "Database migrations completed successfully"
    else
        log_error "Database migrations failed"
        exit 1
    fi
}

# Build and deploy services
deploy_services() {
    log_info "Building and deploying services..."
    
    # Pull latest images
    docker-compose -f docker-compose.production.yml pull
    
    # Build new images
    docker-compose -f docker-compose.production.yml build --no-cache
    
    # Stop existing services
    docker-compose -f docker-compose.production.yml down
    
    # Start new services
    docker-compose -f docker-compose.production.yml up -d
    
    # Wait for services to be healthy
    log_info "Waiting for services to be healthy..."
    sleep 30
    
    # Check service health
    if check_health; then
        log_info "All services are healthy"
    else
        log_error "Some services are not healthy"
        docker-compose -f docker-compose.production.yml logs
        exit 1
    fi
}

# Check service health
check_health() {
    log_info "Checking service health..."
    
    # Check backend
    backend_health=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/health || echo "000")
    if [[ "$backend_health" != "200" ]]; then
        log_error "Backend health check failed: $backend_health"
        return 1
    fi
    
    # Check frontend
    frontend_health=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:3000 || echo "000")
    if [[ "$frontend_health" != "200" ]]; then
        log_error "Frontend health check failed: $frontend_health"
        return 1
    fi
    
    # Check database
    if docker ps | grep -q postgres; then
        db_health=$(docker exec postgres pg_isready -U "${DB_USER}" -d "${DB_NAME}" && echo "healthy" || echo "unhealthy")
        if [[ "$db_health" != "healthy" ]]; then
            log_error "Database health check failed"
            return 1
        fi
    fi
    
    return 0
}

# Cleanup old images and containers
cleanup() {
    log_info "Cleaning up old Docker images and containers..."
    
    # Remove unused images
    docker image prune -f
    
    # Remove unused containers
    docker container prune -f
    
    # Remove unused volumes (be careful with this)
    # docker volume prune -f
    
    log_info "Cleanup completed"
}

# Send deployment notification
send_notification() {
    log_info "Sending deployment notification..."
    
    # You can integrate with Slack, Discord, Email, etc.
    # Example with curl to a webhook
    if [[ -n "${DEPLOYMENT_WEBHOOK}" ]]; then
        curl -X POST -H 'Content-type: application/json' \
            --data "{\"text\":\"🚀 Yoruba Cultural Platform deployed successfully!\"}" \
            "${DEPLOYMENT_WEBHOOK}"
    fi
}

# Main deployment function
main() {
    log_info "Starting Yoruba Cultural Platform deployment..."
    
    # Check prerequisites
    check_env_vars
    
    # Create backup
    backup_current
    
    # Run migrations
    run_migrations
    
    # Deploy services
    deploy_services
    
    # Cleanup
    cleanup
    
    # Send notification
    send_notification
    
    log_info "🎉 Deployment completed successfully!"
    log_info "Application is available at: ${API_URL}"
}

# Handle script interruption
trap 'log_error "Deployment interrupted"; exit 1' INT TERM

# Run main function
main "$@"
