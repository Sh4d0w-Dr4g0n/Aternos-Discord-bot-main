# lxml Installation Fix - Working Solution

If you're getting "Failed building wheel for lxml" errors, use this alternative installation method:

## Solution 1: Use System Package + Skip Dependencies

```bash
# Install lxml from system package manager
sudo apt-get update
sudo apt-get install -y python3-lxml

# Activate your virtual environment
cd ~/aternos-bot
source venv/bin/activate

# Install packages one by one, skipping lxml dependencies
pip install discord.py python-dotenv aiohttp

# Install python-aternos WITHOUT building lxml (it will use system package)
pip install python-aternos --no-deps

# Manually install the other python-aternos dependencies that we don't have yet
pip install cloudscraper js2py requests-toolbelt websockets
```

## Solution 2: Upgrade pip Tools and Force Newer lxml

```bash
source venv/bin/activate

# Upgrade pip infrastructure
pip install --upgrade pip setuptools wheel

# Try installing newer lxml version
pip install "lxml>=5.3.0" --no-cache-dir

# If that works, install the rest
pip install -r requirements.txt
```

## Solution 3: Install Everything from System Packages (Easiest)

```bash
# Install all packages from Ubuntu repos (may be slightly older versions)
sudo apt-get update
sudo apt-get install -y \
    python3-pip \
    python3-venv \
    python3-lxml \
    python3-aiohttp \
    python3-requests

# Create virtual environment and install remaining packages
cd ~/aternos-bot
python3 -m venv venv --system-site-packages  # Important: allows access to system packages
source venv/bin/activate

# Install only discord.py and python-dotenv (the ones not in system packages)
pip install discord.py python-dotenv

# Install python-aternos without dependencies (will use system lxml)
pip install python-aternos --no-deps
pip install cloudscraper js2py requests-toolbelt websockets
```

## Solution 4: Skip python-aternos (Alternative Bot Approach)

If lxml continues to be problematic, you can modify the bot to use alternative methods:
- Manual server management through Aternos website
- Use a different Minecraft server hosting service that has official APIs
- Wait for python-aternos library updates

## After Installation - Verify It Works

```bash
python -c "import lxml; print('lxml works!')"
python -c "import python_aternos; print('python-aternos works!')"
python -c "import discord; print('discord.py works!')"
```

If all three commands succeed, your installation is complete and you can run the bot.
