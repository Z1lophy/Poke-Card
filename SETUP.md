# Quick Setup Guide

## Step 1: Get a Discord Bot Token

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section
4. Click "Add Bot" and confirm
5. Under "Token", click "Reset Token" and copy it
6. Enable "Message Content Intent" under "Privileged Gateway Intents"

## Step 2: Invite Bot to Your Server

1. Go to "OAuth2" > "URL Generator"
2. Select scopes: `bot` and `applications.commands`
3. Select bot permissions: `Send Messages`, `Read Message History`, `Use Slash Commands`
4. Copy the generated URL and open it in your browser
5. Select your server and authorize

## Step 3: Set Up the Bot

1. Create a `.env` file in the project root:
```
DISCORD_TOKEN=your_bot_token_here
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the bot:
```bash
python main.py
```

## Step 4: Test the Bot

Once the bot is running, try these commands in your Discord server:
- `/help` - See all available commands
- `/daily` - Claim your first daily reward
- `/pack` - Open your first pack!
- `/collection` - View your cards

Enjoy collecting Pokemon cards! 🎴
