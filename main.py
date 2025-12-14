import phonenumbers
from phonenumbers import NumberParseException, is_valid_number
from concurrent.futures import ThreadPoolExecutor
import csv

def read_phone_numbers(file_path):
    with open(file_path, mode='r') as file:
        reader = csv.reader(file)
        return [row[0] for row in reader]

def verify_phone_number(phone_number, country_code):
    try:
        parsed_number = phonenumbers.parse(phone_number, country_code)
        if is_valid_number(parsed_number):
            return phone_number
    except NumberParseException:
        return None

def save_valid_numbers(valid_numbers, file_path):
    with open(file_path, mode='w', newline='') as file:
        writer = csv.writer(file)
        for number in valid_numbers:
            writer.writerow([number])

def main():
    input_file = r'C:\Users\JUNCTION\Desktop\Location Tracker\india.csv'
    output_file = r'india_valid_numbers.csv'
    country_code = input("Enter the 2-letter country code (e.g., 'US', 'GB', 'PK'): ").strip().upper()
    
    phone_numbers = read_phone_numbers(input_file)
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        valid_numbers = list(filter(None, executor.map(lambda num: verify_phone_number(num, country_code), phone_numbers)))
    # print(valid_numbers)
    save_valid_numbers(valid_numbers, output_file)
    print(f"Valid numbers saved to {output_file}")

if __name__ == "__main__":
    main()