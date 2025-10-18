"""
Constants file for Singapore Airlines Test automation
Contains all hardcoded values to improve maintainability
"""

# Airport codes
AIRPORT_SINGAPORE = "SIN"
AIRPORT_LONDON_HEATHROW = "LHR"

# Currency codes
CURRENCY_SGD = "SGD"
CURRENCY_USD = "USD"

# Miles and points
MILES_REDEEMED = "25000"
MILES_REDEEMED_ALT = "50000"

# PNR (Passenger Name Record) values
PNR_EXAMPLE = "ABC123"
PNR_TEST = "XYZ789"

# Test credit card details
TEST_CARD_NUMBER = "4111111111111111"
TEST_CARD_NAME = "John Doe"
TEST_CARD_CVV = "123"
TEST_CARD_EXPIRY_MONTH = "12"
TEST_CARD_EXPIRY_YEAR = "2025"

# Wait times (in seconds)
WAIT_SHORT = 2
WAIT_MEDIUM = 5
WAIT_LONG = 10
WAIT_EXTRA_LONG = 15

# Email services
EMAIL_SERVICE_MOCK = "mock"
EMAIL_SERVICE_MAILINATOR = "mailinator"
EMAIL_SERVICE_MAILTRAP = "mailtrap"

# Common text values
CABIN_CLASS_ECONOMY = "Economy"
CABIN_CLASS_BUSINESS = "Business"
CABIN_CLASS_FIRST = "First"

# Trip types
TRIP_TYPE_ROUND = "Round trip"
TRIP_TYPE_ONE_WAY = "One way"

# Passenger types
PASSENGER_ADULT = "Adult"
PASSENGER_CHILD = "Child"
PASSENGER_INFANT = "Infant"

# Common URLs and endpoints
BASE_URL = "https://www.singaporeair.com"
LOGIN_ENDPOINT = "/en_UK/ppsclub-krisflyer/registration-login/"

# Form field names and IDs
FIELD_FIRST_NAME = "firstName"
FIELD_LAST_NAME = "lastName"
FIELD_EMAIL = "email"
FIELD_PHONE = "phone"
FIELD_KRISFLYER_NUMBER = "krisFlyerNumber"

# Common XPath patterns
XPATH_BUTTON_PATTERN = "//button[contains(text(), '{}')]"
XPATH_LINK_PATTERN = "//a[contains(text(), '{}')]"
XPATH_INPUT_PATTERN = "//input[@name='{}']"

# Error messages
ERROR_ELEMENT_NOT_FOUND = "Element not found"
ERROR_TIMEOUT = "Operation timed out"
ERROR_INVALID_DATA = "Invalid data provided"

# Success messages
SUCCESS_LOGIN = "Login successful"
SUCCESS_BOOKING = "Booking confirmed"
SUCCESS_PAYMENT = "Payment processed"