import re

def clean_text(text):
    """Removes special characters from text."""
    return re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

def extract_stipend_number(stipend_str):
    """Extracts average numerical stipend value from a string."""
    if not stipend_str:
        return 0

    stipend_str = stipend_str.lower()

    if "unpaid" in stipend_str:
        return 0

    numbers = re.findall(r'\d+', stipend_str.replace(',', ''))

    if not numbers:
        return 0

    numbers = list(map(int, numbers))

    # Return average if it is a range
    return sum(numbers) / len(numbers)

import os
import csv

def save_to_csv(data, filename, mode='w'):
    """Saves a list of dictionaries to a CSV file."""
    if not data:
        return
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    file_exists = os.path.isfile(filename)
    keys = data[0].keys()
    
    with open(filename, mode, newline='', encoding='utf-8') as f:
        dict_writer = csv.DictWriter(f, fieldnames=keys)
        
        # If writing 'w' or if appending to a new file, write header
        if mode == 'w' or not file_exists:
            dict_writer.writeheader()
            
        dict_writer.writerows(data)

def convert_to_csv_bytes(data):
    """Converts a list of dicts to CSV bytes for Streamlit."""
    import io
    if not data:
        return b""
    
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)
    
    return output.getvalue().encode('utf-8')