
"""
This class models the Passenger Details Page for Singapore Airlines.
Contains methods to verify pre-filled member details and enter passenger data.
"""

from core_helpers import Web_App_Helper
try:
    from .constants import *
except ImportError:
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    from constants import *


class SingaporeAirlinesPassengerDetailsPage(Web_App_Helper):
    """
    Page Object for Passenger Details Page
    """

    def start(self):
        """
        Initialize the page
        """
        self.url = "/passenger-details"

    def verify_prefilled_member_details(self):
        """
        Step 6: Verify the logged-in KrisFlyer member's details are pre-filled
        Expected: Personal information (Name, KrisFlyer No.) is accurately pre-populated.
        All mandatory fields are present.
        :return: Dictionary with pre-filled data
        """
        prefilled_data = {}
        
        # Get first name
        first_name_field = self.get_element(
            locator="//input[@id='firstName' or @name='firstName' or contains(@name,'first')]"
        )
        if first_name_field:
            first_name = self.get_attribute(first_name_field, 'value')
            prefilled_data['first_name'] = first_name
            self.write(f"First name pre-filled: {first_name}")
        
        # Get last name
        last_name_field = self.get_element(
            locator="//input[@id='lastName' or @name='lastName' or contains(@name,'last')]"
        )
        if last_name_field:
            last_name = self.get_attribute(last_name_field, 'value')
            prefilled_data['last_name'] = last_name
            self.write(f"Last name pre-filled: {last_name}")
        
        # Get KrisFlyer number
        krisflyer_field = self.get_element(
            locator="//input[@id='krisflyer' or @name='membershipNumber' or contains(@name,'krisflyer')]"
        )
        if krisflyer_field:
            krisflyer_no = self.get_attribute(krisflyer_field, 'value')
            prefilled_data['krisflyer_no'] = krisflyer_no
            self.write(f"KrisFlyer number pre-filled: {krisflyer_no}")
        
        # Get email
        email_field = self.get_element(
            locator="//input[@id='email' or @name='email' or @type='email']"
        )
        if email_field:
            email = self.get_attribute(email_field, 'value')
            prefilled_data['email'] = email
            self.write(f"Email pre-filled: {email}")
        
        # Get phone
        phone_field = self.get_element(
            locator="//input[@id='phone' or @name='phone' or @type='tel']"
        )
        if phone_field:
            phone = self.get_attribute(phone_field, 'value')
            prefilled_data['phone'] = phone
            self.write(f"Phone pre-filled: {phone}")
        
        # Verify mandatory fields are present
        if prefilled_data.get('first_name') and prefilled_data.get('last_name'):
            self.write("Mandatory passenger details are pre-filled correctly")
            prefilled_data['verified'] = True
        else:
            self.write("Warning: Some mandatory fields are not pre-filled", level='warning')
            prefilled_data['verified'] = False
        
        return prefilled_data

    def verify_all_mandatory_fields_present(self):
        """
        Step 6: Verify all mandatory fields are present on the page
        """
        mandatory_fields = {
            'first_name': "//input[@id='firstName' or @name='firstName']",
            'last_name': "//input[@id='lastName' or @name='lastName']",
            'krisflyer': "//input[contains(@name,'krisflyer') or contains(@name,'membership')]",
            'email': "//input[@type='email' or @name='email']",
            'phone': "//input[@type='tel' or @name='phone']"
        }
        
        all_present = True
        for field_name, locator in mandatory_fields.items():
            field = self.get_element(locator=locator)
            if field:
                self.write(f"Mandatory field '{field_name}' is present")
            else:
                self.write(f"Warning: Mandatory field '{field_name}' is missing", level='warning')
                all_present = False
        
        return all_present

    def enter_additional_passenger_data(self, passenger_data=None):
        """
        Enter any additional required passenger data if needed
        :param passenger_data: Dictionary with passenger information
        """
        if not passenger_data:
            return True
        
        # Title (Mr/Ms/Mrs)
        if 'title' in passenger_data:
            title_dropdown = self.get_element(
                locator="//select[@id='title' or @name='title']"
            )
            if title_dropdown:
                self.select_dropdown_option(title_dropdown, passenger_data['title'])
        
        # Date of birth
        if 'dob' in passenger_data:
            dob_field = self.get_element(
                locator="//input[@id='dob' or @name='dateOfBirth']"
            )
            if dob_field:
                self.set_text(dob_field, passenger_data['dob'])
        
        # Nationality
        if 'nationality' in passenger_data:
            nationality_dropdown = self.get_element(
                locator="//select[@id='nationality' or @name='nationality']"
            )
            if nationality_dropdown:
                self.select_dropdown_option(nationality_dropdown, passenger_data['nationality'])
        
        return True

    def proceed_to_seat_selection(self):
        """
        Step 7: Click "Select Seats" to proceed to seat selection page
        """
        select_seats_button = self.get_element(
            locator="//button[contains(text(),'Select Seats') or contains(text(),'Choose seats') or @id='select-seats']"
        )
        
        if select_seats_button:
            self.click_element(select_seats_button)
            self.wait(WAIT_SHORT)
            self.write("Proceeding to seat selection page")
            return True
        
        # Alternative: Continue button
        continue_button = self.get_element(
            locator="//button[contains(text(),'Continue') or contains(text(),'Next')]"
        )
        if continue_button:
            self.click_element(continue_button)
            self.wait(WAIT_SHORT)
            self.write("Proceeding to next step")
            return True
        
        return False

    def verify_page_loaded(self):
        """
        Verify that the passenger details page has loaded
        """
        page_heading = self.get_element(
            locator="//h1[contains(text(),'Passenger') or contains(text(),'Traveler') or contains(text(),'Details')]"
        )
        return page_heading is not None
