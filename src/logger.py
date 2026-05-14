import logging
import os
from datetime import datetime

# ── Log file setup ──
log_filename = f"scraper_{datetime.now().strftime('%Y_%m_%d_%H_%M')}.log"
log_dir = os.path.join(os.getcwd(), "logs")
os.makedirs(log_dir, exist_ok=True)
log_filepath = os.path.join(log_dir, log_filename)

# ── Format ──
LOG_FORMAT = "[%(asctime)s] %(name)s - %(levelname)s - %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# ── Handlers ──
handlers = [
   
    logging.FileHandler(log_filepath),
    
    logging.StreamHandler()
]

# ── Basic config ──
logging.basicConfig(
    level=logging.INFO,
    format=LOG_FORMAT,
    datefmt=DATE_FORMAT,
    handlers=handlers
)