#Input-> .xlsx (Containing web page url)
#Output-> .html
import os
import pandas as pd
import requests
from bs4 import BeautifulSoup

#Function for validating user input
def path_validator(input_path):
    if os.path.exists(input_path) and os.path.isdir(input_path):
        print(f"Validation successful for {input_path}.")
        return True
    # print(f"Error: Invalid folder path! {input_path}")
    return False

#Function for validating Excel files
def excel_validator(file_path):
    return file_path.endswith(('.xlsx', '.xls'))

#Function for downloading the web page
def download_page(url, output_dir, file_index):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        filename = f"file_{file_index}.html" # Creating the file name
        filepath = os.path.join(output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f: # Writing the file
            f.write(soup.prettify())
        return True, filename
    except Exception as e:
        return False, str(e)

# Function for excel processing
def process_excel(excel_path, column_name, output_dir, log_data, file_index_start):
    if not os.path.exists(output_dir): # Checking if the output directory exists or not
        os.makedirs(output_dir) # If not then creating the o/p directory

    df = pd.read_excel(excel_path)

    if column_name not in df.columns: # Checking whether url column name provided by user is there in excel or not
        print(f"Column '{column_name}' not found in {os.path.basename(excel_path)}. Skipping this file.")
        return file_index_start  # Skip this file

    file_index = file_index_start

    # Iterating over the urls by dropping null
    for idx, val in df[column_name].dropna().items():
        url = str(val).strip()
        if not url:
            continue
        success, info = download_page(url, output_dir, file_index)
        # Adding data into the list for generating log
        log_data.append({
            'Excel File': os.path.basename(excel_path),
            'Row': idx + 2,
            'URL': url,
            'Status': 'Success' if success else 'Failed',
            'File': info if success else '',
            'Error': '' if success else info
        })
        print(f"{'✓' if success else '✗'} file_{file_index}.html -> {url}")
        file_index += 1

    return file_index  # Return the updated index for naming.

if __name__=="__main__":
    try:
        excel_folder = input("Please enter folder path containing Excel files: ") # Input folder containing Excel files
        if not path_validator(excel_folder):
            raise Exception()
    except Exception as e:
        print("Invalid folder path received!")
    else:
        try:
            url_column_name = input("Please enter column name having URL's: ") # Column name input
            output_directory = input("Please enter folder path for saving output: ") # Output directory input
            if not path_validator(output_directory):
                raise Exception()
        except Exception as e:
            print("Directory expected! File path received.")
        else:
            log_file_name = input("Please enter name for your log file (e.g., download_log.csv): ") # Log file name input
            log_data = []  # List to store log info
            file_index = 1  # Start file naming from 1

            for each_excel in os.listdir(excel_folder):
                excel_path = os.path.join(excel_folder, each_excel)
                if excel_validator(excel_path):
                    print(f"Working file-> {each_excel}")# Only process Excel files
                    file_index = process_excel(excel_path, url_column_name, output_directory, log_data, file_index)

            # Creating the dataframe of log to write it in csv format
            log_df = pd.DataFrame(log_data)
            log_df.to_csv(log_file_name, index=False)
            print(f"\nDownload complete. Log saved to: {log_file_name}")
