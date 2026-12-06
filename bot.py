"""Discord helper for an Aternos-hosted Minecraft server.

This bot does not automate Aternos website actions. /start and /stop
open the official Aternos control panel for a human to operate manually.
Public Minecraft status is queried with mcstatus.
"""

from __future__ import annotations

import asyncio
import logging
import os
from typing import Any

import discord
from discord import app_commands
from mcstatus import BedrockServer, JavaServer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger("aternos-discord-helper")

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "").strip()
SERVER_ADDRESS = os.getenv("MINECRAFT_SERVER_ADDRESS", "").strip()
SERVER_EDITION = os.getenv("MINECRAFT_EDITION", "java").strip().lower()
PANEL_URL = os.getenv("ATERNOS_PANEL_URL", "https://aternos.org/server/").strip()
GUILD_ID_RAW = os.getenv("DISCORD_GUILD_ID", "").strip()

if not DISCORD_TOKEN:
    raise SystemExit("Missing DISCORD_TOKEN environment variable.")
if SERVER_EDITION not in {"java", "bedrock"}:
    raise SystemExit("MINECRAFT_EDITION must be 'java' or 'bedrock'.")
if not PANEL_URL.startswith(("https://", "http://")):
    raise SystemExit("ATERNOS_PANEL_URL must be an HTTP(S) URL.")

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)
_synced = False


def panel_view() -> discord.ui.View:
    view = discord.ui.View(timeout=300)
    view.add_item(
        discord.ui.Button(
            label="Open Aternos control panel",
            style=discord.ButtonStyle.link,
            url=PANEL_URL,
        )
    )
    return view


def fetch_server_status() -> Any:
    """Perform a public Minecraft status ping; no Aternos login is used."""
    if not SERVER_ADDRESS:
        raise ValueError(
            "Server address is not configured. Set the MINECRAFT_SERVER_ADDRESS "
            "repository variable, for example: myserver.aternos.me:12345"
        )

    server_type = BedrockServer if SERVER_EDITION == "bedrock" else JavaServer
    server = server_type.lookup(SERVER_ADDRESS)
    return server.status()


async def get_status() -> Any:
    return await asyncio.wait_for(asyncio.to_thread(fetch_server_status), timeout=15)


def status_embed(status: Any) -> discord.Embed:
    players = status.players
    online = int(players.online)
    maximum = int(players.max)
    embed = discord.Embed(
        title="Minecraft server status",
        description="The server responded to a public Minecraft status ping.",
        color=discord.Color.green(),
    )
    embed.add_field(name="Status", value="ONLINE", inline=True)
    embed.add_field(name="Players", value=f"{online}/{maximum}", inline=True)
    embed.add_field(name="Latency", value=f"{status.latency:.0f} ms", inline=True)
    embed.add_field(name="Address", value=f"`{SERVER_ADDRESS}`", inline=False)
    version = getattr(getattr(status, "version", None), "name", None)
    if version:
        embed.add_field(name="Version", value=str(version)[:100], inline=True)
    return embed


@tree.command(name="panel", description="Open your Aternos server control panel")
async def panel(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(
        "Open Aternos and manage your server from its official control panel.",
        view=panel_view(),
        ephemeral=True,
    )


@tree.command(name="start", description="Open Aternos so you can start your server")
async def start(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(
        "**Manual start required.** Open the Aternos panel and press **Start**. "
        "This bot does not log into or automate Aternos.",
        view=panel_view(),
        ephemeral=True,
    )


@tree.command(name="stop", description="Open Aternos so you can stop your server")
async def stop(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(
        "**Manual stop required.** Open the Aternos panel and press **Stop**. "
        "This bot does not log into or automate Aternos.",
        view=panel_view(),
        ephemeral=True,
    )


@tree.command(name="status", description="Check whether your Minecraft server is reachable")
async def status(interaction: discord.Interaction) -> None:
    await interaction.response.defer(ephemeral=True, thinking=True)
    try:
        result = await get_status()
        await interaction.followup.send(embed=status_embed(result), ephemeral=True)
    except Exception as exc:  # Network/DNS/server-offline errors are shown safely.
        message = str(exc)
        if len(message) > 700:
            message = message[:700] + "…"
        await interaction.followup.send(
            f"**Server is offline or unreachable.**\n`{message}`\n\n"
            "Use `/panel` to open Aternos.",
            view=panel_view(),
            ephemeral=True,
        )


@tree.command(name="players", description="Show public online-player information")
async def players(interaction: discord.Interaction) -> None:
    await interaction.response.defer(ephemeral=True, thinking=True)
    try:
        result = await get_status()
        online = int(result.players.online)
        maximum = int(result.players.max)
        sample = getattr(result.players, "sample", None) or []
        names = [str(getattr(player, "name", player)) for player in sample[:20]]
        detail = "\n".join(f"• {name}" for name in names) if names else (
            "Player names are not exposed by this server's status response."
        )
        await interaction.followup.send(
            f"**Players online: {online}/{maximum}**\n{detail}",
            ephemeral=True,
        )
    except Exception as exc:
        await interaction.followup.send(
            f"Could not retrieve players: `{str(exc)[:500]}`",
            view=panel_view(),
            ephemeral=True,
        )


@tree.command(name="info", description="Show configured Minecraft server information")
async def info(interaction: discord.Interaction) -> None:
    edition = SERVER_EDITION.title()
    address = SERVER_ADDRESS or "Not configured"
    embed = discord.Embed(title="Minecraft server information", color=discord.Color.blurple())
    embed.add_field(name="Edition", value=edition, inline=True)
    embed.add_field(name="Address", value=f"`{address}`", inline=False)
    embed.add_field(name="Control panel", value=PANEL_URL, inline=False)
    embed.set_footer(text="Server start/stop actions are completed manually on Aternos.")
    await interaction.response.send_message(embed=embed, ephemeral=True)


@client.event
async def on_ready() -> None:
    global _synced
    if not _synced:
        try:
            if GUILD_ID_RAW:
                guild = discord.Object(id=int(GUILD_ID_RAW))
                tree.copy_global_to(guild=guild)
                synced = await tree.sync(guild=guild)
                log.info("Synced %d command(s) to Discord guild %s", len(synced), GUILD_ID_RAW)
            else:
                synced = await tree.sync()
                log.info("Synced %d global command(s)", len(synced))
            _synced = True
        except Exception:
            log.exception("Could not sync Discord application commands")
    log.info("Connected to Discord as %s", client.user)


if __name__ == "__main__":
    client.run(DISCORD_TOKEN, log_handler=None)
