import random
import pandas as pd
import time
import playwright
from playwright.sync_api import sync_playwright

meta_data = []

with sync_playwright() as p:
          browser = p.chromium.launch(
              headless=False,
              args=["--disable-blink-features=AutomationControlled"]
          )
          page = browser.new_page()
          for page_num in range(1,5):    
            url=f"https://www.flipkart.com/search?q=laptops&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={page_num}" 
            page.goto(url)
            # Wait for the page to load
            page.wait_for_load_state("domcontentloaded")
            page.wait_for_selector("a.k7wcnx")

            cards = page.locator("a.k7wcnx").all()
            print(f"Found {len(cards)} product cards on the page {page_num}.")
            for card in cards:
                  try:
                      
                      title=card.locator("div.RG5Slk").inner_text()
                  except Exception as e:
                      title=None
                      print(f"Error extracting title: {e}")

                  try:
                       price=card.locator(".hZ3P6w ").inner_text().replace("₹","")

                  except Exception as e:
                      price=None
                      print(f"Error extracting price: {e}") 

                  try:
                       rating=card.locator(".MKiFS6").inner_text()
                  except Exception as e:
                       rating=None
                       print(f"Error extracting rating: {e}")

                  try:
                      num_reviews = card.locator("span.PvbNMB > span > span").first.inner_text().replace("Ratings", "")   
                  except Exception as e:
                       num_reviews=None
                       print(f"Error extracting number of reviews: {e}")  

                  try:
                       link=card.get_attribute("href")
                       full_link=f"https://www.flipkart.com{link}"
                       print(f"Extracted link: {full_link}")
                  except Exception as e:
                       full_link=None
                       print(f"Error extracting product link: {e}")  

                  try:
                       discount=card.locator(".HQe8jr").inner_text().replace("% off", "")
                  except Exception as e:
                       discount=None
                       print(f"Error extracting discount: {e}")                                            
                    
                  meta_data.append({"title":title,"price":price,"rating":rating,"num_reviews":num_reviews, "link": full_link, "discount(%)": discount})
          

          browser.close()

df=pd.DataFrame(meta_data)
print(df)
print(len(df)) 
