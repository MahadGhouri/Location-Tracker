import phonenumbers
from phonenumbers import timezone
from phonenumbers import geocoder
from phonenumbers import carrier
from phonenumbers import NumberParseException, number_type, PhoneNumberType, region_code_for_number, is_possible_number, is_valid_number

# This script retrieves the time zone, geographical location, and service provider of a phone number.

number = input("Enter the phone number with country code: ")

try:
    phone_number = phonenumbers.parse(number)
except NumberParseException as e:
    print(f"Error: {e}")
    exit()

time_zone = timezone.time_zones_for_number(phone_number)

print(f"Time Zone: {str(time_zone)}")  

geo_location = geocoder.description_for_number(phone_number, "en")
if not geo_location:
    geo_location = "Unknown"
print(f"location: {geo_location}")

service = carrier.name_for_number(phone_number, "en")
if not service:
    service = "Unknown"
print(f"Service Provider: {service}")

# Additional data extraction
country_code = phone_number.country_code
national_number = phone_number.national_number
region = region_code_for_number(phone_number)
num_type = number_type(phone_number)
possible = is_possible_number(phone_number)
valid = is_valid_number(phone_number)

print(f"Country Code: {country_code}")
print(f"National Number: {national_number}")
print(f"Region: {region}")

type_map = {
    PhoneNumberType.MOBILE: "Mobile",
    PhoneNumberType.FIXED_LINE: "Fixed Line",
    PhoneNumberType.FIXED_LINE_OR_MOBILE: "Fixed Line or Mobile",
    PhoneNumberType.TOLL_FREE: "Toll Free",
    PhoneNumberType.PREMIUM_RATE: "Premium Rate",
    PhoneNumberType.SHARED_COST: "Shared Cost",
    PhoneNumberType.VOIP: "VoIP",
    PhoneNumberType.PERSONAL_NUMBER: "Personal Number",
    PhoneNumberType.PAGER: "Pager",
    PhoneNumberType.UAN: "UAN",
    PhoneNumberType.VOICEMAIL: "Voicemail",
    PhoneNumberType.UNKNOWN: "Unknown"
}
print(f"Number Type: {type_map.get(num_type, 'Unknown')}")
print(f"Possible Number: {possible}")
print(f"Valid Number: {valid}")

