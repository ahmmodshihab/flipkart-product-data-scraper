from src.scraper import EcommerceScraper
from src.logger import logging

log= logging.getLogger(__name__)

if __name__ == "__main__":
    scraper = EcommerceScraper()
    scraper.run()
    log.info("Scraping completed successfully.")