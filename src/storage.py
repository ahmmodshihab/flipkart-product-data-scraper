import os
import sys
import pandas as pd
from src.exception import CustomException
from src.logger import logging
import openpyxl

log= logging.getLogger(__name__)

class DataStore:
    def __init__(self):
        
        self.meta_data = []
   
        
    def add_product(self, product_info):
        try: 
           if product_info:              
             self.meta_data.append(product_info)
        except Exception as e:
            raise CustomException(e, sys)

    def output_folder(self, folder_path):
        try:  
          if not os.path.exists(folder_path) :
              os.makedirs(folder_path)
        except Exception as e:
            raise CustomException(e, sys)      


    def save_to_csv(self, filename):
        try:
           if not self.meta_data:        
            return 
           df = pd.DataFrame(self.meta_data)
           df.to_csv(filename, index=False)

           log.info(f"Data saved to CSV file: {filename}")
        except Exception as e:
            raise CustomException(e, sys)

    def save_to_excel(self, filename):
        try:
            if not self.meta_data:
                return
            df = pd.DataFrame(self.meta_data)

            with pd.ExcelWriter(filename, engine="openpyxl") as writer:
               df.to_excel(writer, index=False, sheet_name="Products")
            
               # Auto-size columns
               worksheet = writer.sheets["Products"]
               for col in worksheet.columns:
                  max_len = max(len(str(cell.value or "")) for cell in col)
                  worksheet.column_dimensions[col[0].column_letter].width = min(max_len + 4, 50)
        
        
            log.info(f"Data saved to Excel file: {filename}")
        except Exception as e:
            raise CustomException(e, sys)