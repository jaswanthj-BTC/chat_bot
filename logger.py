import logging
import os

# Creating a logs directory if it doesn't exist
if not os.path.exists("logs"):
    os.makedirs("logs")

# Configure logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/chatbot.log"),  # Save logs to file
        # logging.StreamHandler()  # Also print to console
    ]
)

logger = logging.getLogger(__name__)
#