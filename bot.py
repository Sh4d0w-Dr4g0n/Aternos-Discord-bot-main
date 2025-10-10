import discord
from discord import app_commands
from discord.ext import commands
import python_aternos as aternos
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
ATERNOS_USERNAME = os.getenv('ATERNOS_USERNAME')
ATERNOS_PASSWORD = os.getenv('ATERNOS_PASSWORD')

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

aternos_client = None
server = None

@bot.event
async def on_ready():
    global aternos_client, server
    print(f'{bot.user} has connected to Discord!')
    
    try:
        print('Logging into Aternos...')
        aternos_client = aternos.Client.from_credentials(ATERNOS_USERNAME, ATERNOS_PASSWORD)
        
        servers = aternos_client.list_servers()
        if servers:
            server = servers[0]
            print(f'Connected to Aternos server: {server.domain}')
        else:
            print('No Aternos servers found!')
    except Exception as e:
        print(f'Error connecting to Aternos: {e}')
    
    try:
        synced = await bot.tree.sync()
        print(f'Synced {len(synced)} command(s)')
    except Exception as e:
        print(f'Failed to sync commands: {e}')

@bot.tree.command(name='start', description='Start the Aternos server')
async def start_server(interaction: discord.Interaction):
    await interaction.response.defer()
    
    if not server:
        await interaction.followup.send('❌ No Aternos server connected!')
        return
    
    try:
        status = server.status()
        if status == 'online':
            await interaction.followup.send('✅ Server is already running!')
            return
        
        await interaction.followup.send('🚀 Starting server... This may take a few minutes.')
        server.start()
        
        await asyncio.sleep(5)
        await interaction.followup.send(f'✅ Server started successfully!\n**Address:** `{server.domain}:{server.port}`')
    except Exception as e:
        await interaction.followup.send(f'❌ Error starting server: {str(e)}')

@bot.tree.command(name='stop', description='Stop the Aternos server')
async def stop_server(interaction: discord.Interaction):
    await interaction.response.defer()
    
    if not server:
        await interaction.followup.send('❌ No Aternos server connected!')
        return
    
    try:
        status = server.status()
        if status == 'offline':
            await interaction.followup.send('ℹ️ Server is already offline!')
            return
        
        server.stop()
        await interaction.followup.send('🛑 Server stopped successfully!')
    except Exception as e:
        await interaction.followup.send(f'❌ Error stopping server: {str(e)}')

@bot.tree.command(name='status', description='Check the Aternos server status')
async def server_status(interaction: discord.Interaction):
    await interaction.response.defer()
    
    if not server:
        await interaction.followup.send('❌ No Aternos server connected!')
        return
    
    try:
        status = server.status()
        
        embed = discord.Embed(
            title='🖥️ Aternos Server Status',
            color=discord.Color.green() if status == 'online' else discord.Color.red()
        )
        
        embed.add_field(name='Status', value=f'**{status.upper()}**', inline=False)
        embed.add_field(name='Domain', value=f'`{server.domain}`', inline=True)
        
        if status == 'online':
            embed.add_field(name='Port', value=f'`{server.port}`', inline=True)
            try:
                players = server.players()
                embed.add_field(
                    name='Players Online',
                    value=f'{players.online}/{players.max}',
                    inline=True
                )
                if players.list:
                    player_names = ', '.join(players.list)
                    embed.add_field(name='Players', value=player_names, inline=False)
            except:
                pass
        
        await interaction.followup.send(embed=embed)
    except Exception as e:
        await interaction.followup.send(f'❌ Error checking server status: {str(e)}')

@bot.tree.command(name='players', description='View players currently online')
async def view_players(interaction: discord.Interaction):
    await interaction.response.defer()
    
    if not server:
        await interaction.followup.send('❌ No Aternos server connected!')
        return
    
    try:
        status = server.status()
        if status != 'online':
            await interaction.followup.send('ℹ️ Server is offline! No players can be online.')
            return
        
        players = server.players()
        
        embed = discord.Embed(
            title='👥 Players Online',
            color=discord.Color.blue()
        )
        
        embed.add_field(
            name='Player Count',
            value=f'{players.online}/{players.max}',
            inline=False
        )
        
        if players.list:
            player_names = '\n'.join(players.list)
            embed.add_field(name='Online Players', value=player_names, inline=False)
        else:
            embed.add_field(name='Online Players', value='No players online', inline=False)
        
        await interaction.followup.send(embed=embed)
    except Exception as e:
        await interaction.followup.send(f'❌ Error fetching players: {str(e)}')

@bot.tree.command(name='info', description='Get server information')
async def server_info(interaction: discord.Interaction):
    await interaction.response.defer()
    
    if not server:
        await interaction.followup.send('❌ No Aternos server connected!')
        return
    
    try:
        embed = discord.Embed(
            title='📊 Server Information',
            color=discord.Color.purple()
        )
        
        embed.add_field(name='Domain', value=f'`{server.domain}`', inline=False)
        embed.add_field(name='Status', value=server.status().upper(), inline=True)
        
        try:
            embed.add_field(name='Software', value=server.software or 'Unknown', inline=True)
        except:
            pass
        
        try:
            embed.add_field(name='Version', value=server.version or 'Unknown', inline=True)
        except:
            pass
        
        await interaction.followup.send(embed=embed)
    except Exception as e:
        await interaction.followup.send(f'❌ Error fetching server info: {str(e)}')

if __name__ == '__main__':
    if not DISCORD_TOKEN:
        print('ERROR: DISCORD_TOKEN not found in environment variables!')
        exit(1)
    if not ATERNOS_USERNAME or not ATERNOS_PASSWORD:
        print('ERROR: ATERNOS_USERNAME or ATERNOS_PASSWORD not found in environment variables!')
        exit(1)
    
    bot.run(DISCORD_TOKEN)
