import sys
from playwright.sync_api import sync_playwright, TimeoutError
from src.exception import CustomException
from playwright_stealth import Stealth
from src.parser import parse_product_card
from src.storage import DataStore
from src.config import CONFIG
from src.logger import logging
import time
import random
import os

log = logging.getLogger(__name__)

class EcommerceScraper:
    def __init__(self, config=CONFIG):
        self.config = config
        self.base_url = config["base_url"]

        
    def block_resources(self, route):
      try:
        blocked_types =self.config["blocked_resource_types"]
        if route.request.resource_type in blocked_types:
            route.abort()
        else:
            route.continue_()

      except Exception as e:
        log.error(f"Error occurred while blocking resources: {e}")
        raise CustomException(e, sys)      


    def create_browser(self, playwright):
        try:
          browser = playwright.chromium.launch(
              headless=self.config["headless"],
              args=["--disable-blink-features=AutomationControlled"]
          ) 

          log.info("Browser launched successfully.")
          return browser
            
        except Exception as e:
          raise CustomException(e, sys) 
    
    def create_context(self, browser):
      try:
        context = browser.new_context(
            
            user_agent=self.config["user_agent"],        
            viewport={"width": 1536, "height": 864},
            locale="en-US",          
            timezone_id=self.config["timezone_id"],         
            geolocation=self.config["geolocation"],
            permissions=["geolocation"]
        ) 

        log.info("Browser context created successfully.")
        return context 
      
      except Exception as e:
        raise CustomException(e, sys)
  
    def setup_page(self, context):
      try:
        page = context.new_page()

        Stealth().apply_stealth_sync(page)

        page.route("**/*", self.block_resources)
        
        page.set_extra_http_headers(self.config["headers"])

        log.info("Page setup completed successfully.")
        return page
      except Exception as e:
        raise CustomException(e, sys)
      
    def scrape_pages(self,page):
       
       base_url=self.config["base_url"]
       max_pages=self.config["max_page_number"]
       search_query = self.config.get("search_query", "laptops")
       all_product_data = []

       try:
          for page_num in range(1, max_pages + 1):    
              #url=f"https://www.flipkart.com/search?q=laptops&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={page_num}" 
              url = f"https://www.flipkart.com/search?q={search_query}&page={page_num}"
              page.goto(url, wait_until="domcontentloaded", timeout=60000)

              log.info(f"Navigated to page {page_num} successfully.")
              # Wait for the page to load
              page.wait_for_load_state("domcontentloaded")
              page.wait_for_selector("a.k7wcnx")

              cards = page.locator("a.k7wcnx").all()

              if not cards:
                  log.info(f"No products on page {page_num}. Stopping.")
                  break
              log.info(f"Found {len(cards)} laptops on the page {page_num}.")

              for card in cards:
                                      
                    try:
                        product_data=parse_product_card(card,base_url)
                        all_product_data.append(product_data)
              
                        
                    except Exception as e:
                        log.error(f"Error parsing product card: {e}")
                        continue
              log.info(f"Parsed and appended product data for card on page {page_num} successfully")
                    
              time.sleep(random.uniform(self.config["min_delay"], self.config["max_delay"]))      
        
       except TimeoutError as te:
          log.error(f"Timeout while loading page: {te}")
       except Exception as e:
          log.error(f"Unexpected error occurred: {e}")
          raise CustomException(e, sys)
       log.info("Finished scraping pages.")

       
       return all_product_data  
    
    def store_data(self, all_product_data):
       try:
          output_dir=self.config["output_dir"]
          csv_file=self.config["csv_file"]
          excel_file=self.config["excel_file"]

          store = DataStore()
          for product_data in all_product_data:
              store.add_product(product_data)
          store.output_folder(output_dir)
          
          store.save_to_csv(csv_file)
          store.save_to_excel(excel_file)
          log.info(f"Data stored successfully in {csv_file} and {excel_file}.")

       except Exception as e:
          log.error(f"Error storing data: {e}")
          raise CustomException(e, sys)      


    def run(self):
      try:
          with sync_playwright() as p:
              browser = self.create_browser(p)
              context = self.create_context(browser)
              page = self.setup_page(context)
              
              all_products = self.scrape_pages(page)
              
              if all_products:
                  self.store_data(all_products)
                  log.info(f"Total products scraped: {len(all_products)}")
              else:
                  log.warning(" No products found!")
              
              browser.close()
              
      except Exception as e:
          raise CustomException(e, sys)

