import webserver
import discord
from discord.ext import commands
import google.generativeai as genai
import os

DISCORD_TOKEN= os.environ['discordkey']
GEMINI_API_KEY= os.environ['geminikey']

genai.configure(api_key=GEMINI_API_KEY)

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents = intents)

@bot.command(name='q')
async def q(ctx, *, question):
    if not question:
        await ctx.send("Please provide a q")
        return
    
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(question)
        if response and hasattr(response, 'text'):
            response_text = response.text
            for chunk in[response_text[i:i + 1900] for i in range(0, len(response_text), 1900)]:
                await ctx.send(chunk)
    except Exception as e:
        await ctx.send(f"An error has occured while processing your request: {e}")
webserver.keep_alive()
bot.run(DISCORD_TOKEN)