# Docker Deployment Guide

This guide will help you run the Aternos Discord Bot using Docker on your Lubuntu server. Docker completely eliminates all dependency and build issues!

## Prerequisites

- Docker and Docker Compose installed on your Lubuntu server
- Discord bot token
- Aternos account credentials

## Installation

### 1. Install Docker

```bash
# Update package list
sudo apt-get update

# Install Docker
sudo apt-get install -y docker.io docker-compose

# Start Docker service
sudo systemctl start docker
sudo systemctl enable docker

# Add your user to docker group (to run without sudo)
sudo usermod -aG docker $USER

# Log out and back in, or run:
newgrp docker
```

### 2. Setup the Bot

```bash
# Create directory for the bot
mkdir -p ~/aternos-bot
cd ~/aternos-bot

# Copy these files to the directory:
# - Dockerfile
# - docker-compose.yml
# - bot.py
# - requirements.txt
# - .env (with your credentials)
```

### 3. Create Environment File

Create a `.env` file with your credentials:

```bash
nano .env
```

Add the following:
```
DISCORD_TOKEN=your_discord_bot_token_here
ATERNOS_USERNAME=your_aternos_username
ATERNOS_PASSWORD=your_aternos_password
```

Save and exit (Ctrl+X, Y, Enter)

### 4. Build and Run

```bash
# Build the Docker image
docker-compose build

# Start the bot (runs in background)
docker-compose up -d

# View logs to verify it's running
docker-compose logs -f
```

## Managing the Bot

### View Logs
```bash
docker-compose logs -f
```

### Stop the Bot
```bash
docker-compose down
```

### Restart the Bot
```bash
docker-compose restart
```

### Rebuild After Code Changes
```bash
docker-compose down
docker-compose build
docker-compose up -d
```

### Check Status
```bash
docker-compose ps
```

## Auto-Start on Boot

Docker Compose with `restart: unless-stopped` automatically starts the bot when your server reboots.

To verify:
```bash
sudo systemctl status docker
```

## Troubleshooting

### Bot not starting
```bash
# Check logs
docker-compose logs

# Rebuild image
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Update bot code
```bash
# After editing bot.py
docker-compose down
docker-compose up -d --build
```

### Remove everything and start fresh
```bash
docker-compose down
docker system prune -a
# Then rebuild from step 4
```

## Advantages of Docker

✅ No dependency issues - everything is contained  
✅ No lxml build problems - pre-built in container  
✅ Easy to update and manage  
✅ Consistent across all systems  
✅ Auto-restart on crashes  
✅ Auto-start on system boot  

## File Structure

```
~/aternos-bot/
├── Dockerfile           # Docker build instructions
├── docker-compose.yml   # Docker Compose configuration
├── bot.py              # Bot code
├── requirements.txt    # Python dependencies
├── .env               # Your credentials (create this)
└── .dockerignore      # Files to exclude from image
```

## Quick Commands Reference

```bash
# Start bot
docker-compose up -d

# Stop bot
docker-compose down

# View logs
docker-compose logs -f

# Restart bot
docker-compose restart

# Rebuild and restart
docker-compose up -d --build

# Check status
docker ps
```

That's it! Your bot will now run reliably in Docker without any dependency issues.
