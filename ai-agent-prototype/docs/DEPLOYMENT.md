# Deployment Guide

## Production Deployment

### Prerequisites
- Docker & Docker Compose
- Ubuntu 20.04 LTS atau lebih baru
- Minimum 4GB RAM, 20GB Storage
- Domain untuk production

### Step 1: Server Setup

```bash
# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Verify installation
docker --version
docker-compose --version
```

### Step 2: Clone & Setup

```bash
# Clone repository
git clone https://github.com/rakhmat4/ELITE.git
cd ELITE/ai-agent-prototype

# Copy environment file
cp .env.example .env

# Edit .env dengan production settings
nano .env
```

### Step 3: Configure Environment

Edit `.env`:

```env
# Backend
BACKEND_ENV=production
BACKEND_PORT=8000

# Database
DATABASE_URL=postgresql://prod_user:strong_password@postgres:5432/mayora_ai_db

# LLM
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-xxxxx  # Your OpenAI API Key
OPENAI_MODEL=gpt-4

# Vector DB
VECTOR_DB_TYPE=weaviate
VECTOR_DB_URL=http://weaviate:8080

# Frontend
FRONTEND_PORT=3000
REACT_APP_API_URL=https://your-domain.com/api

# Security
JWT_SECRET=generate_very_long_random_string_here
CORS_ORIGINS=https://your-domain.com

# Blackbox
BLACKBOX_API_KEY=your_blackbox_key
```

### Step 4: SSL/TLS Setup (Nginx Reverse Proxy)

```bash
# Install Nginx
sudo apt-get install nginx -y

# Create Nginx config
sudo nano /etc/nginx/sites-available/mayora-ai
```

Nginx config:

```nginx
upstream backend {
    server backend:8000;
}

upstream frontend {
    server frontend:3000;
}

server {
    listen 80;
    server_name your-domain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;

    client_max_body_size 50M;

    location /api {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location / {
        proxy_pass http://frontend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/mayora-ai /etc/nginx/sites-enabled/

# Test Nginx
sudo nginx -t

# Setup SSL with Certbot
sudo apt-get install certbot python3-certbot-nginx -y
sudo certbot certonly --standalone -d your-domain.com

# Restart Nginx
sudo systemctl restart nginx
```

### Step 5: Launch Containers

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

### Step 6: Database Migrations

```bash
# Run migrations
docker-compose exec backend alembic upgrade head

# Verify database
docker-compose exec postgres psql -U postgres -d mayora_ai_db -c "\dt"
```

### Step 7: Initialize Training Modules

```bash
# Copy training modules
docker cp training-modules/ mayora_backend:/app/data/

# Process and index modules
docker-compose exec backend python -m scripts.index_modules
```

## Monitoring & Maintenance

### Health Check

```bash
# Check all services
curl https://your-domain.com/health

# Check API
curl https://your-domain.com/api/v1/health
```

### Backup

```bash
# Backup database
docker-compose exec postgres pg_dump -U postgres mayora_ai_db > backup.sql

# Backup volumes
sudo tar -czf backup.tar.gz postgres_data redis_data weaviate_data
```

### Logs

```bash
# View all logs
docker-compose logs

# Follow backend logs
docker-compose logs -f backend

# View specific container
docker logs -f mayora_backend
```

### Updates

```bash
# Pull latest code
git pull

# Rebuild images
docker-compose build --no-cache

# Restart services
docker-compose up -d
```

## Scaling (Optional)

```yaml
# Untuk production, gunakan kubernetes atau multiple backend instances
# Contoh docker-compose dengan 2 backend instances:

backend-1:
  build: ./backend
  ports:
    - "8001:8000"

backend-2:
  build: ./backend
  ports:
    - "8002:8000"

# Nginx akan load balance antara keduanya
```
