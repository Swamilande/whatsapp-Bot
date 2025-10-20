"""Configuration for EngineerX Auto Agent."""
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
WHATSAPP_PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
WHATSAPP_RECIPIENT_ID = os.getenv("WHATSAPP_RECIPIENT_ID")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-3.5-turbo")

# Scheduler: run every 6 hours by default. We'll interpret either cron or interval.
SCHEDULE_CRON = os.getenv("SCHEDULE_CRON", "0 */6 * * *")

# Pipeline settings
MAX_ITEMS_PER_RUN = int(os.getenv("MAX_ITEMS_PER_RUN", "10"))
