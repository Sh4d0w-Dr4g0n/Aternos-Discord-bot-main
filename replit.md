# Aternos Discord Bot Project

## Overview
A Discord bot built with Python 3.11 that allows users to control their Aternos Minecraft server through Discord slash commands. The bot uses the python-aternos library to interact with Aternos servers.

## Project Structure
- `bot.py` - Main Discord bot application with slash commands
- `.env` - Environment variables (Discord token, Aternos credentials)
- `.env.example` - Example environment file template
- `requirements.txt` - Python dependencies
- `README.md` - Comprehensive setup and deployment documentation
- `.gitignore` - Git ignore file for Python projects

## Features Implemented
1. Discord slash commands for server control
2. Start/stop Aternos server functionality
3. Server status checking with embedded messages
4. Player list viewing
5. Server information display
6. Error handling and user-friendly messages

## Technologies Used
- Python 3.11
- discord.py (v2.6.4+) - Discord bot framework
- python-aternos (v3.0.6+) - Aternos API wrapper
- python-dotenv - Environment variable management
- aiohttp - Async HTTP client

## Configuration
The bot requires three environment variables:
- `DISCORD_TOKEN` - Discord bot token from Discord Developer Portal
- `ATERNOS_USERNAME` - Aternos account username
- `ATERNOS_PASSWORD` - Aternos account password

## Deployment
The bot is designed to run on a Lubuntu server with detailed instructions provided in README.md for:
- Manual execution
- Systemd service (recommended for production)
- Screen session (alternative method)

## Important Notes
- Using automation with Aternos violates their Terms of Service
- The bot connects to the first server in the Aternos account
- Server startup may take several minutes due to Aternos queue system

## Recent Changes
- 2025-10-10: Initial project setup with Discord slash commands
- 2025-10-10: Integrated python-aternos library for server control
- 2025-10-10: Created comprehensive deployment documentation for Lubuntu
- 2025-10-10: Discord bot successfully deployed with 5 synced commands (/start, /stop, /status, /players, /info)
- 2025-10-10: Added warnings about python-aternos library compatibility issues with current Aternos security measures
- 2025-10-10: Created Docker deployment solution to solve lxml build issues on newer Ubuntu versions
- 2025-10-10: Added Docker Compose configuration for easy deployment and management

## User Preferences
None specified yet.
