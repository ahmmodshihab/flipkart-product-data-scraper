import sys

def error_message_detail(error, error_detail: sys):
    
    _, _, exc_tb = error_detail.exc_info()

    # ← Safe check
    if exc_tb is None:
        return f"Error: {str(error)}"

    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno

    error_message = (
        f"Error occurred in script: [{file_name}] "
        f"at line: [{line_number}] "
        f"message: [{str(error)}]"
    )

    return error_message


class CustomException(Exception):
    def __init__(self, error, error_details: sys):
        self.error_message = error_message_detail(error, error_details)
        super().__init__(self.error_message)    

    def __str__(self):
        return self.error_message