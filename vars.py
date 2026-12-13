
# Add your details here and then deploy by clicking on HEROKU Deploy button
import os
from os import environ

API_ID = int(environ.get("API_ID", "22114233"))
API_HASH = environ.get("API_HASH", "d7abcec5c967414fadb1d438fa05ebea")
BOT_TOKEN = environ.get("BOT_TOKEN", "9147688409:AAGeVVWmnCc5SA1qCjQRBe48Y4-C6c5z0UA")

OWNER = int(environ.get("OWNER", "1403488629"))
CREDIT = environ.get("CREDIT", "𝙎𝘼HIL 𝘽𝙊𝙏𝙎")
cookies_file_path = os.getenv("cookies_file_path", "youtube_cookies.txt")

TOTAL_USER = os.environ.get('TOTAL_USERS', '1403488629').split(',')
TOTAL_USERS = [int(user_id) for user_id in TOTAL_USER]

AUTH_USER = os.environ.get('AUTH_USERS', '1403488629').split(',')
AUTH_USERS = [int(user_id) for user_id in AUTH_USER]
if int(OWNER) not in AUTH_USERS:
    AUTH_USERS.append(int(OWNER))
