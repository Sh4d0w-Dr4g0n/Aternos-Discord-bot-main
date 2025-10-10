# Aternos Discord Bot

A Discord bot to control your Aternos Minecraft server using slash commands. Built with Python 3.11 and the python-aternos library.

## Features

- 🚀 **Start/Stop Server** - Control your Aternos server from Discord
- 📊 **Server Status** - Check if your server is online or offline
- 👥 **Player List** - View who's currently playing
- 📝 **Server Info** - Get detailed server information
- 🎮 **Slash Commands** - Modern Discord slash command interface

## Available Commands

- `/start` - Start the Aternos server
- `/stop` - Stop the Aternos server
- `/status` - Check server status and player count
- `/players` - View currently online players
- `/info` - Get server information

## Setup Instructions

### Prerequisites

- Python 3.11 or higher
- An Aternos account with at least one server
- A Discord bot token ([Create one here](https://discord.com/developers/applications))

### Installation Options

You can deploy this bot using either **Docker (Recommended)** or **Manual Installation**.

---

## 🐳 Docker Installation (Recommended - No Dependency Issues!)

Docker completely eliminates all lxml and dependency problems. See **[DOCKER_SETUP.md](DOCKER_SETUP.md)** for full instructions.

**Quick Start:**
```bash
# Install Docker
sudo apt-get update && sudo apt-get install -y docker.io docker-compose

# Setup bot
mkdir -p ~/aternos-bot && cd ~/aternos-bot
# Copy bot files here (Dockerfile, docker-compose.yml, bot.py, requirements.txt)

# Create .env with your credentials
nano .env

# Build and run
docker-compose build
docker-compose up -d

# View logs
docker-compose logs -f
```

**Benefits:**
- ✅ Zero dependency issues
- ✅ No lxml build problems
- ✅ Auto-restart on crashes
- ✅ Auto-start on system boot
- ✅ Easy to manage and update

---

## 📋 Manual Installation on Lubuntu Server

#### 1. Install Python 3.11

First, check if Python 3.11+ is already installed:
```bash
python3 --version
```

**If Python 3.11 or newer is already installed**, skip to step 2.

**If you need to install Python 3.11**, try these methods:

**Method 1: Direct installation (Ubuntu 23.04+)**
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip git -y
```

**Method 2: Using deadsnakes PPA (Ubuntu 22.04 and older)**
```bash
sudo apt update
sudo apt install software-properties-common -y
sudo add-apt-repository ppa:deadsnakes/ppa -y
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip git -y
```

**Method 3: If above methods fail, use your system's Python 3**
```bash
# Check Python version
python3 --version

# Install venv and pip for your Python version
sudo apt update
sudo apt install python3-venv python3-pip git -y

# Use 'python3' instead of 'python3.11' in all following commands
```

#### 2. Clone or Download the Project

```bash
# Create a directory for the bot
mkdir -p ~/aternos-bot
cd ~/aternos-bot

# Copy all bot files to this directory
```

#### 3. Install Dependencies

```bash
# Create a virtual environment (use python3.11 or python3 based on what you installed)
python3.11 -m venv venv
# OR if using system Python 3:
# python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

#### 4. Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit the .env file with your credentials
nano .env
```

Add your credentials to the `.env` file:

```
DISCORD_TOKEN=your_discord_bot_token_here
ATERNOS_USERNAME=your_aternos_username
ATERNOS_PASSWORD=your_aternos_password
```

**Note:** Using Aternos automation is against their Terms of Service. Use at your own risk.

#### 5. Set Up Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application
3. Go to the "Bot" section and create a bot
4. Copy the bot token and add it to your `.env` file
5. Enable the following Privileged Gateway Intents:
   - Message Content Intent
   - Server Members Intent (optional)
6. Go to OAuth2 > URL Generator:
   - Select `bot` and `applications.commands` scopes
   - Select bot permissions: `Send Messages`, `Use Slash Commands`, `Embed Links`
   - Copy the generated URL and invite the bot to your server

### Running the Bot

#### Manual Run

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Run the bot
python bot.py
```

#### Run as a Background Service (Recommended)

Create a systemd service to run the bot automatically:

```bash
# Create service file
sudo nano /etc/systemd/system/aternos-bot.service
```

Add the following content (replace `YOUR_USERNAME` with your actual username):

```ini
[Unit]
Description=Aternos Discord Bot
After=network.target

[Service]
Type=simple
User=YOUR_USERNAME
WorkingDirectory=/home/YOUR_USERNAME/aternos-bot
Environment="PATH=/home/YOUR_USERNAME/aternos-bot/venv/bin"
ExecStart=/home/YOUR_USERNAME/aternos-bot/venv/bin/python bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start the service:

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable the service to start on boot
sudo systemctl enable aternos-bot.service

# Start the service
sudo systemctl start aternos-bot.service

# Check status
sudo systemctl status aternos-bot.service
```

#### Useful Service Commands

```bash
# Stop the bot
sudo systemctl stop aternos-bot.service

# Restart the bot
sudo systemctl restart aternos-bot.service

# View logs
sudo journalctl -u aternos-bot.service -f

# Disable auto-start
sudo systemctl disable aternos-bot.service
```

### Using Screen (Alternative Method)

If you prefer using screen instead of systemd:

```bash
# Install screen
sudo apt install screen -y

# Start a new screen session
screen -S aternos-bot

# Run the bot
source venv/bin/activate
python bot.py

# Detach from screen: Press Ctrl+A, then D

# Reattach to screen
screen -r aternos-bot

# Kill the screen session
screen -X -S aternos-bot quit
```

## Troubleshooting

### lxml Installation Fails (Building wheel error)

**This is the most common installation issue!** The python-aternos library requires lxml, which needs C libraries to compile.

**Solution - Install system dependencies first:**
```bash
sudo apt-get update
sudo apt-get install -y \
    libxml2-dev \
    libxslt1-dev \
    python3-dev \
    build-essential \
    zlib1g-dev
```

Then retry installing the requirements:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**Alternative solution (use pre-compiled system package):**
```bash
sudo apt-get install python3-lxml
# Then install other requirements
pip install discord.py python-dotenv aiohttp python-aternos
```

### Bot doesn't respond to commands
- Make sure you've invited the bot with the correct permissions
- Ensure slash commands are synced (check bot startup logs)
- Wait a few minutes after inviting the bot for commands to appear

### Aternos connection errors
- Verify your Aternos credentials in the `.env` file
- Check if Aternos has changed their API (the python-aternos library might need updates)
- Note: Aternos may detect and block automated access

### Python version issues
- Ensure you're using Python 3.8+: `python3 --version`
- Make sure the virtual environment is activated
- If using Python 3.13, ensure you have lxml >= 5.3.0

## Important Notes

⚠️ **Critical Warnings**:

1. **Terms of Service Violation**: Using automated tools with Aternos is against their Terms of Service. Your account may be banned.

2. **python-aternos Library Issues**: As of 2024-2025, the python-aternos library may have compatibility issues due to:
   - Aternos implementing Cloudflare protection
   - Changes to Aternos' private API
   - CAPTCHA requirements
   
   If you encounter errors like `'ip'` KeyError or login failures, the library may not work with current Aternos security measures. Consider alternative solutions or manual server management.

3. **Functionality Notes**:
   - The bot connects to the first Aternos server in your account
   - Only one user can control the server through the bot
   - Server startup may take several minutes depending on Aternos queue

## License

This project uses the python-aternos library which is provided as-is. Please respect Aternos Terms of Service.

## Support

If you encounter issues:
1. Check the bot logs: `sudo journalctl -u aternos-bot.service -f`
2. Verify all credentials are correct in `.env`
3. Ensure Python 3.11 and all dependencies are installed
4. Make sure your Aternos account has at least one server
