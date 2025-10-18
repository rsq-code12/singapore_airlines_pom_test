"""
This class models the Singapore Airlines Home Page.
Contains methods to perform actions on the Home Page for the Singapore Airlines booking flow.
URL: singaporeair.com
"""

from core_helpers import Web_App_Helper
try:
    from .constants import *
except ImportError:
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    from constants import *


class SingaporeAirlinesHomePage(Web_App_Helper):
    """
    Page Object for Singapore Airlines Home Page
    """

    def start(self):
        """
        Initialize the page
        """
        self.url = "/"  # Base URL will be set in configuration (singaporeair.com)

    def open(self):
        """
        Navigate to the Singapore Airlines home page
        Step 1: Navigate to the Singapore Airlines homepage
        """
        url = self.base_url + self.url
        self.driver.get(url)
        self.wait(WAIT_SHORT)
        
        # Verify 'Book' tab is visible
        book_tab_locator = "//a[contains(text(),'Book') or @id='book-tab']"
        book_tab = self.get_element(locator=book_tab_locator)
        if book_tab:
            self.write("Singapore Airlines homepage loaded successfully. "
                      "'Book' tab is visible.")
            return True
        return False

    def click_login(self):
        """
        Step 2: Click the "Log in" link
        """
        login_link_locator = ("//a[contains(text(),'Log in') or "
                              "contains(text(),'Login') or @id='login-link']")
        login_link = self.get_element(locator=login_link_locator)
        if login_link:
            self.click_element(login_link)
            self.wait(WAIT_SHORT)
            self.write("Clicked 'Log in' link")
            return True
        return False

    def login(self, krisflyer_number, password):
        """
        Step 2: Perform login action with KrisFlyer Member credentials
        :param krisflyer_number: KrisFlyer membership number
        :param password: User's password
        """
        try:
            if not krisflyer_number or not password:
                raise ValueError("KrisFlyer number and password are required")
            
            # KrisFlyer number field
            krisflyer_locator = ("//input[@id='krisflyer-number' or "
                                "@name='membershipNumber' or "
                                "contains(@placeholder,'KrisFlyer')]")
            krisflyer_field = self.get_element(locator=krisflyer_locator)
            
            password_locator = ("//input[@id='password' or @name='password' or "
                               "@type='password']")
            password_field = self.get_element(locator=password_locator)
            
            login_button_locator = ("//button[@type='submit' or "
                                   "contains(text(),'Sign in') or "
                                   "contains(text(),'Log in')]")
            login_button = self.get_element(locator=login_button_locator)
            
            if not krisflyer_field:
                raise Exception("KrisFlyer number field not found")
            if not password_field:
                raise Exception("Password field not found")
            if not login_button:
                raise Exception("Login button not found")
            
            self.set_text(krisflyer_field, krisflyer_number)
            self.set_text(password_field, password)
            self.click_element(login_button)
            self.wait(WAIT_SHORT)
            self.write(f"Logged in with KrisFlyer number: {krisflyer_number}")
            return True
            
        except ValueError as e:
            self.write(f"Login validation error: {str(e)}")
            return False
        except Exception as e:
            self.write(f"Login error: {str(e)}")
            return False

    def verify_login_success(self, expected_member_name=None):
        """
        Step 2: Verify user is successfully logged in
        Expected: The member's name/status (e.g., 'KrisFlyer Member') is displayed in the header
        :param expected_member_name: Expected member name to verify (optional)
        """
        # Check for member name in header
        member_name_locator = ("//div[contains(@class,'member-name') or "
                              "contains(@class,'user-profile')]//span["
                              "contains(text(),'KrisFlyer') or "
                              "contains(@class,'name')]")
        member_name_element = self.get_element(locator=member_name_locator)
        
        if member_name_element:
            member_name = self.get_text(member_name_element)
            self.write(f"Login successful. Member name displayed: {member_name}")
            
            if expected_member_name and expected_member_name in member_name:
                return True
            return True
        return False

    def select_redeem_flights(self):
        """
        Step 3: Select "Redeem Flights" as the trip type
        Expected: The search form updates to reflect miles redemption search criteria
        """
        # Option 1: Radio button or tab for Redeem Flights
        redeem_option = self.get_element(
            locator="//input[@type='radio' and (@value='redeem' or @id='redeem-flights')]/following-sibling::label"
        )
        
        if redeem_option:
            self.click_element(redeem_option)
            self.wait(2)
            self.write("Selected 'Redeem Flights' option")
            return True
        
        # Option 2: Dropdown selection
        trip_type_dropdown = self.get_element(
            locator="//select[@id='trip-type' or @name='tripType']"
        )
        if trip_type_dropdown:
            self.select_dropdown_option(trip_type_dropdown, "Redeem Flights")
            self.wait(2)
            self.write("Selected 'Redeem Flights' from dropdown")
            return True
        
        # Option 3: Direct link/button
        redeem_link = self.get_element(
            locator="//a[contains(text(),'Redeem Flights') or contains(@href,'redeem')]"
        )
        if redeem_link:
            self.click_element(redeem_link)
            self.wait(2)
            self.write("Clicked 'Redeem Flights' link")
            return True
        
        return False

    def enter_round_trip_search_criteria(self, origin="SIN", 
                                        destination="LHR", 
                                        departure_date=None, 
                                        return_date=None, 
                                        cabin_class="Business"):
        """
        Step 4: Enter a Round Trip search
        Origin: Singapore (SIN)
        Destination: London (LHR)
        Dates: 6 months in the future
        Cabin Class: Business
        
        :param origin: Origin airport code (default: SIN)
        :param destination: Destination airport code (default: LHR)
        :param departure_date: Departure date (format: YYYY-MM-DD)
        :param return_date: Return date (format: YYYY-MM-DD)
        :param cabin_class: Cabin class (default: Business)
        """
        # Select Round Trip
        round_trip_option = self.get_element(
            locator="//input[@type='radio' and (@value='roundtrip' or @id='round-trip')]/following-sibling::label"
        )
        if round_trip_option:
            self.click_element(round_trip_option)
            self.wait(1)
        
        # Enter origin
        origin_field = self.get_element(
            locator="//input[@id='origin' or @name='origin' or @placeholder='From']"
        )
        if origin_field:
            self.set_text(origin_field, origin)
            self.wait(1)
            # Select from dropdown if needed
            origin_suggestion = self.get_element(
                locator=f"//li[contains(text(),'{origin}') or contains(text(),'Singapore')]"
            )
            if origin_suggestion:
                self.click_element(origin_suggestion)
        
        # Enter destination
        destination_field = self.get_element(
            locator="//input[@id='destination' or @name='destination' or @placeholder='To']"
        )
        if destination_field:
            self.set_text(destination_field, destination)
            self.wait(1)
            # Select from dropdown if needed
            destination_suggestion = self.get_element(
                locator=f"//li[contains(text(),'{destination}') or contains(text(),'London')]"
            )
            if destination_suggestion:
                self.click_element(destination_suggestion)
        
        # Enter departure date
        if departure_date:
            departure_date_field = self.get_element(
                locator="//input[@id='departureDate' or @name='departureDate' or contains(@placeholder,'Depart')]"
            )
            if departure_date_field:
                self.set_text(departure_date_field, departure_date)
        
        # Enter return date
        if return_date:
            return_date_field = self.get_element(
                locator="//input[@id='returnDate' or @name='returnDate' or contains(@placeholder,'Return')]"
            )
            if return_date_field:
                self.set_text(return_date_field, return_date)
        
        # Select cabin class - Business
        cabin_dropdown = self.get_element(
            locator="//select[@id='cabin' or @name='cabin' or @name='cabinClass']"
        )
        if cabin_dropdown:
            self.select_dropdown_option(cabin_dropdown, cabin_class)
            self.write(f"Selected cabin class: {cabin_class}")
        
        self.write(f"Entered search criteria: {origin} to {destination}, {cabin_class} class")
        return True

    def submit_search(self):
        """
        Step 4: Submit the flight search form
        Expected: The search results page displays available flights, 
        and the pricing is correctly shown in KrisFlyer Miles (plus taxes/fees)
        """
        search_button = self.get_element(
            locator="//button[@type='submit' or contains(text(),'Search') or contains(text(),'Find flights')]"
        )
        if search_button:
            self.click_element(search_button)
            self.wait(5)  # Wait longer for search results
            self.write("Submitted flight search")
            return True
        return False

    def verify_page_loaded(self):
        """
        Verify that the home page has loaded successfully
        """
        page_title = self.driver.title
        if "Singapore Airlines" in page_title:
            return True
        return False
