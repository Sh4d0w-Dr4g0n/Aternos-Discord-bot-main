# 🚀 Quick Start Guide - Aternos Discord Bot

## Which Installation Method Should I Use?

### 🐳 Docker (RECOMMENDED) ✅
**Best for: Everyone, especially if you had lxml build issues**

- ✅ No dependency problems
- ✅ Works on all Ubuntu/Lubuntu versions
- ✅ Auto-restart and easy management
- 📖 Guide: See [DOCKER_SETUP.md](DOCKER_SETUP.md)

### 📋 Manual Installation
**Best for: Advanced users who want direct control**

- ⚠️ May have lxml build issues on newer Ubuntu
- 📖 Guide: See README.md (Manual Installation section)
- 🔧 If you get errors: See [INSTALL_FIX.md](INSTALL_FIX.md)

---

## 🐳 Docker Quick Start (3 Steps)

### Step 1: Install Docker
```bash
sudo apt-get update
sudo apt-get install -y docker.io docker-compose
sudo usermod -aG docker $USER
newgrp docker
```

### Step 2: Setup Bot Files
```bash
mkdir -p ~/aternos-bot
cd ~/aternos-bot

# Download/copy these files to this directory:
# - Dockerfile
# - docker-compose.yml
# - bot.py
# - requirements.txt

# Create .env file with your credentials
nano .env
```

**In .env file, add:**
```
DISCORD_TOKEN=your_discord_bot_token
ATERNOS_USERNAME=your_aternos_username
ATERNOS_PASSWORD=your_aternos_password
```

### Step 3: Run the Bot
```bash
docker-compose build
docker-compose up -d
docker-compose logs -f
```

**That's it!** Your bot is now running 24/7.

---

## 📱 Discord Bot Setup

Before running the bot, you need a Discord bot token:

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" → Give it a name
3. Go to "Bot" → Click "Add Bot"
4. Copy the token (use for DISCORD_TOKEN in .env)
5. Enable these intents (if needed):
   - Presence Intent
   - Server Members Intent
   - Message Content Intent (optional)
6. Go to OAuth2 → URL Generator:
   - Scopes: `bot`, `applications.commands`
   - Permissions: `Send Messages`, `Use Slash Commands`, `Embed Links`
7. Copy the URL and invite bot to your server

---

## ✅ Available Commands

Once the bot is running, use these slash commands in Discord:

- `/start` - Start your Aternos server
- `/stop` - Stop your Aternos server
- `/status` - Check server status and player count
- `/players` - View online players
- `/info` - Get server information

---

## 🔧 Managing Your Docker Bot

```bash
# View logs
docker-compose logs -f

# Stop bot
docker-compose down

# Restart bot
docker-compose restart

# Update bot code
docker-compose down
docker-compose up -d --build
```

---

## ⚠️ Important Warnings

1. **Aternos ToS**: Using automation violates Aternos Terms of Service. Your account may be banned.

2. **python-aternos Issues**: The library may have compatibility issues with current Aternos security (Cloudflare). You might see login errors like `'ip'` - this is a known issue with the library.

3. **Server Availability**: The bot connects to your first Aternos server. Make sure you have at least one server in your account.

---

## 📁 Project Files

- `bot.py` - Discord bot code
- `Dockerfile` - Docker build instructions  
- `docker-compose.yml` - Docker Compose config
- `requirements.txt` - Python dependencies
- `.env` - Your credentials (create this)
- `DOCKER_SETUP.md` - Full Docker guide
- `README.md` - Complete documentation
- `INSTALL_FIX.md` - Troubleshooting manual installation

---

## 🆘 Need Help?

- **lxml build errors?** → Use Docker (eliminates this issue)
- **Bot not responding?** → Check logs: `docker-compose logs -f`
- **Aternos connection fails?** → Verify credentials in `.env`
- **Commands not showing?** → Wait 5-10 minutes after inviting bot

For detailed troubleshooting, see the respective guide files.
