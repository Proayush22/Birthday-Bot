import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

# Set up logging
handler = logging.FileHandler('discord.log', mode='w', encoding='utf-8')
logging.basicConfig(handlers=[handler], level=logging.INFO)

# Set up intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Store users currently in the safeword challenge
active_challenges = {}

@bot.event
async def on_ready():
    print(f"🎉 Birthday bot is online and ready to celebrate!")
    print(f"Logged in as {bot.user}")

@bot.event
async def on_member_join(member):
    """When someone joins the server, send them a birthday greeting and start the safeword challenge"""
    try:
        # Send initial greeting
        await member.send(f"Happy Birthday {member.name}, or rather Aadya Jain. You're the Birthday Girl!!")
        
        # Wait a moment for dramatic effect
        await asyncio.sleep(2)
        
        # Start the safeword challenge
        await start_safeword_challenge(member)
        
    except discord.Forbidden:
        print(f"Could not send DM to {member.name} - they may have DMs disabled")
    except Exception as e:
        print(f"Error sending birthday message to {member.name}: {e}")

async def start_safeword_challenge(member):
    """Start the safeword challenge for a member"""
    user_id = member.id
    active_challenges[user_id] = {
        'attempts': 0,
        'max_attempts': 5,
        'member': member
    }
    
    await member.send("Now we're gonna play a little game, I need you to tell me the safeword.")
    await member.send(f"You have {active_challenges[user_id]['max_attempts']} chances. Now think back, what's the safeword!?")

@bot.event
async def on_message(message):
    """Handle messages, especially for safeword checking"""
    # Don't respond to the bot's own messages
    if message.author == bot.user:
        return
    
    # Only handle DMs for safeword challenge
    if isinstance(message.channel, discord.DMChannel):
        user_id = message.author.id
        
        # Check if user is in an active challenge
        if user_id in active_challenges:
            await handle_safeword_attempt(message)
            return
    
    # Process other commands
    await bot.process_commands(message)

async def handle_safeword_attempt(message):
    """Handle a safeword attempt from a user"""
    user_id = message.author.id
    challenge = active_challenges[user_id]
    
    user_input = message.content.strip().lower()
    correct_safeword = "pineapple"
    
    challenge['attempts'] += 1
    
    if user_input == correct_safeword:
        # Correct safeword!
        await message.author.send("YAYAYAYAYA You got the safeword")
        await reveal_birthday_message(message.author)
        del active_challenges[user_id]
        
    elif challenge['attempts'] >= challenge['max_attempts']:
        # Out of attempts
        await message.author.send(f"You've used all {challenge['max_attempts']} attempts >:((")
        await asyncio.sleep(2)
        await message.author.send(f"But it's your birthdayyyy, so here's the safeword anyway: **{correct_safeword}** 🍍")
        await asyncio.sleep(4)
        await reveal_birthday_message(message.author)
        del active_challenges[user_id]
        
    else:
        # Wrong answer, but still have attempts left
        remaining = challenge['max_attempts'] - challenge['attempts']
        await message.author.send(f"no! You have {remaining} attempts remaining.")
        await message.author.send("Try again.")

async def reveal_birthday_message(member):
    """Reveal the special birthday message"""
    await member.send("Here's your message")
    await asyncio.sleep(4)
    
    birthday_letter = """

Dear Aadya Jain,

Wow I can't believe you're 18, you're finally the same age as me :). Seriously though, happy Birthday to one of the most amazing people I know! I again don't know how well you'll recieve this with boundaries and everything and this may be the last gift I ever make you but it was good to actually do something in my life that wasn't party or see people this week. This is also your first birthday away from home and I hope you have a great day and do something special! Lowk not a lot changes when you turn 18 except ig you can make a stock account and get your actual drivers license, but YOU'RE FINALLY LEGALLL. Honestly I miss you a lot and you're like half the reason I didn't try to get with the girl at the party even though I tell my friends its because she nearly got with Adish. I can't emphasize how much I appreciate the kind of person you are especially after I came to college, you're genuine and try to help others and friendly and fun. It's cliche but I really mean it, you will do amazing things at Cornell.

I hope you liked this,
Ayush Sinha

"""
    
    await member.send(birthday_letter)
    await asyncio.sleep(20)
    await member.send("Now go enjoy life and have the most wonderful birthday ever! ")

@bot.command(name='reset_challenge')
async def reset_challenge(ctx):
    """Command to reset someone's safeword challenge (for testing/debugging)"""
    if ctx.author.id in active_challenges:
        del active_challenges[ctx.author.id]
        await ctx.send("Your safeword challenge has been reset!")
    else:
        await ctx.send("You don't have an active challenge to reset.")

@bot.command(name='test_birthday')
async def test_birthday(ctx):
    """Command to test the birthday flow without joining the server"""
    await ctx.send("Starting birthday test in DMs...")
    await start_safeword_challenge(ctx.author)

# Error handling
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return  # Ignore unknown commands
    print(f"Command error: {error}")

# Run the bot
if __name__ == "__main__":
    if token:
        bot.run(token)
    else:
        print("❌ Error: DISCORD_TOKEN not found in environment variables!")
        print("Make sure you have a .env file with your bot token.")
