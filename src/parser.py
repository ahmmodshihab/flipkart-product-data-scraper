import sys
from src.config import CONFIG
from src.exception import CustomException
 
def price_to_float(price_with_text):
    try:
        price_str = price_with_text.replace("₹", "").replace(",", "").strip() 
        return float(price_str) if price_str else 0.0
    except Exception as e:
        raise CustomException(e, sys) 
    
def review_text_to_int(review_text):
    try:
        review_str = review_text.replace("Ratings", "").replace("\xa0", "").replace(",", "").strip() 
        return int(review_str) if review_str else 0
    except Exception as e:
        raise CustomException(e, sys)    

def parse_product_card(card,base_url):

    try:  
        # title      
        title_el=card.locator("div.RG5Slk")
        title=title_el.inner_text() if title_el.count() > 0 else "Unknown"

        # price    
        price_el=card.locator(".hZ3P6w ")
        price_with_text=price_el.inner_text() if price_el.count() > 0 else "0"
        price=price_to_float(price_with_text)

        # rating 
        rating_el=card.locator(".MKiFS6")
        ratting_str=rating_el.inner_text() if rating_el.count() > 0 else "0"
        ratting=float(ratting_str) if ratting_str else 0


        # number of reviews
        num_reviews_el = card.locator("span.PvbNMB > span > span").first
        num_reviews_with_text = num_reviews_el.inner_text() if num_reviews_el.count() > 0 else "0"
        num_reviews = review_text_to_int(num_reviews_with_text)

        # product link
        link=card.get_attribute("href")
        full_link=f"{base_url}{link}"
          
        # discount 
        discount_el=card.locator(".HQe8jr")
        discount_str=discount_el.inner_text().replace("% off", "") if discount_el.count() > 0 else "0"
        discount=float(discount_str) if discount_str else 0

        return {"title":title,                
                "rating":ratting,
                "num_reviews":num_reviews,
                "discount(%)": discount,
                "price":price, 
                "link": full_link 
                }

    except Exception as e:
         raise CustomException(e,sys)    