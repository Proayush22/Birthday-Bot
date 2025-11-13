🎉 Birthday Discord Bot

A fun and personalized Discord bot that automatically greets new members with a birthday message and starts a “Safeword Challenge” game through DMs — all leading up to a heartfelt birthday message reveal.

This project uses the Discord.py library and can be easily deployed to Discloud
 for free hosting.

🚀 Features

🎂 Automatic Birthday Greeting — Sends a custom welcome message when a user joins the server.

🔐 Word Game — The user must guess the correct safeword to reveal the final birthday message.

📨 Private DM Interactions — All interactions happen privately through DMs for a more personal experience.

🧠 Attempt Tracking — Each user gets 5 chances to guess the safeword.

💬 Custom Birthday Letter Reveal — Displays a personalized letter after the challenge ends.

⚙️ Debug Commands

!reset_challenge — Resets a user’s challenge progress.

!test_birthday — Tests the entire birthday flow without joining the server.

🧾 Logging — Saves bot events and errors in discord.log.

🛠️ Setup
1. Clone the Repository
git clone https://github.com/proayush22/birthday-bot.git
cd birthday-bot

2. Install Dependencies

Make sure you have Python 3.8+ installed, then run:

pip install -r requirements.txt


If you don’t have a requirements.txt yet, here’s what you’ll need:

discord.py
python-dotenv

3. Create a .env File

Create a .env file in the project root directory and add your Discord bot token:

DISCORD_TOKEN=your_bot_token_here


⚠️ Important: Never share your bot token publicly. Treat it like a password.

4. Run the Bot Locally
python main.py


You should see:

🎉 Birthday bot is online and ready to celebrate!
Logged in as YourBotName

☁️ Deploying to Discloud

This bot is optimized for Discloud, a cloud hosting platform for Discord bots.

Steps:

Create an account on Discloud
.

Install the Discloud CLI
.

Log in using:

discloud login


Zip your bot’s folder (include .env).

Upload it:

discloud upload yourbot.zip


Your bot will go online automatically! 🎉

🧠 How It Works
1. New Member Joins

When someone joins, the bot sends a DM like:

“Happy Birthday [name], or rather Aadya Jain. You're the Birthday Girl!!”

Then it begins the Safeword Challenge.

2. The Safeword Challenge

The bot prompts:

“Now we're gonna play a little game, I need you to tell me the safeword.”

The user has 5 attempts to guess the safeword (pineapple 🍍 by default).

3. Reveal Message

Once the correct safeword is guessed (or attempts run out), the bot sends a heartfelt message and a final birthday note.

🧩 Commands
Command	Description
!reset_challenge	Resets your safeword challenge progress
!test_birthday	Runs the full birthday flow in DMs (for testing)
🪲 Troubleshooting

Bot not responding?
Make sure the token in .env is correct and that the bot has permission to read messages and send DMs.

Can’t DM users?
The user may have DMs disabled from server members. The bot will print a warning in the console.

Error: DISCORD_TOKEN not found
Ensure your .env file exists and is formatted correctly.

📄 Logging

All logs are written to:

discord.log


Useful for debugging when hosting on Discloud or testing locally.

🧑‍💻 Credits

Created by: Ayush Sinha
A personal creative project made for a special birthday celebration ❤️

🪶 License

This project is open-source under the MIT License
.