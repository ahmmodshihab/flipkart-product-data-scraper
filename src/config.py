# config.py

CONFIG = {
    # ── Target ──
    "base_url": "https://www.flipkart.com",
   
    # ── pagination ──
    "max_page_number": 4,   
                
    
    # ── Output ──
    "output_dir": "output",
    "csv_file": "output/products.csv",
    "excel_file": "output/products.xlsx",
    "log_file": "logs/scraper.log",
    
    # ── Browser ──
    "headless": False,
    "user_agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"  ),

    "timezone_id": "Asia/Dhaka",
    "geolocation": {"longitude": 90.41168, "latitude": 23.91960},

    # ── Speed & Safety ──
    "concurrent_pages": 4,
    "min_delay": 1,
    "max_delay": 3,
    "max_retries": 3,
    "timeout": 30000,

    # -blocked resources-
     "blocked_resource_types": ["image", "stylesheet", "font", "media"],

    # - headers -
    "headers": {
        "Accept": (
            "text/html,application/xhtml+xml,"
            "application/xml;q=0.9,image/avif,"
            "image/webp,*/*;q=0.8"               #
        ),
        "Accept-Language": "en-US,en;q=0.9,bn;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Cache-Control": "max-age=0",
        "Sec-Fetch-Dest": "document",             #
        "Sec-Fetch-Mode": "navigate",             # 
        "Sec-Fetch-Site": "none",                 # 
    },


    "search_query": "laptops"
    
    
}