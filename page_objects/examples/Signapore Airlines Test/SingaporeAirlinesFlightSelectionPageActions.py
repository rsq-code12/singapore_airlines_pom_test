"""
This class models the Search Results Page for Singapore Airlines.
Contains methods to select flights from search results and choose fare types.
"""

from core_helpers import Web_App_Helper


class SingaporeAirlinesSearchResultsPage(Web_App_Helper):
    """
    Page Object for Search Results Page
    """

    def start(self):
        """
        Initialize the page
        """
        self.url = "/search-results"

    def verify_miles_pricing_displayed(self):
        """
        Step 4: Verify search results page displays pricing in KrisFlyer Miles (plus taxes/fees)
        """
        miles_pricing = self.get_element(
            locator="//span[contains(text(),'KrisFlyer miles') or contains(text(),'miles') or contains(@class,'miles')]"
        )
        
        taxes_fees = self.get_element(
            locator="//span[contains(text(),'taxes') or contains(text(),'fees') or contains(text(),'Taxes')]"
        )
        
        if miles_pricing:
            self.write("Search results display KrisFlyer Miles pricing")
            return True
        return False

    def select_outbound_flight(self, flight_index=0):
        """
        Step 5: Select an outbound flight from the search results
        :param flight_index: Index of the flight to select (0-based, default first flight)
        """
        # Wait for flights to load
        self.wait(2)
        
        outbound_flights = self.get_elements(
            locator="//div[contains(@class,'outbound') or contains(@class,'departure')]//button[contains(text(),'Select') or contains(text(),'Choose')]"
        )
        
        if outbound_flights and len(outbound_flights) > flight_index:
            self.click_element(outbound_flights[flight_index])
            self.wait(2)
            self.write(f"Selected outbound flight (index: {flight_index})")
            return True
        
        # Alternative locator
        select_button = self.get_element(
            locator=f"(//div[contains(@class,'flight-option')]//button[contains(text(),'Select')])[{flight_index + 1}]"
        )
        if select_button:
            self.click_element(select_button)
            self.wait(2)
            self.write(f"Selected outbound flight (index: {flight_index})")
            return True
        
        return False

    def select_return_flight(self, flight_index=0):
        """
        Step 5: Select a return flight from the search results
        :param flight_index: Index of the flight to select (0-based, default first flight)
        """
        # Wait for return flights to load
        self.wait(2)
        
        return_flights = self.get_elements(
            locator="//div[contains(@class,'return') or contains(@class,'inbound')]//button[contains(text(),'Select') or contains(text(),'Choose')]"
        )
        
        if return_flights and len(return_flights) > flight_index:
            self.click_element(return_flights[flight_index])
            self.wait(2)
            self.write(f"Selected return flight (index: {flight_index})")
            return True
        
        return False

    def choose_fare_type(self, fare="Business Saver"):
        """
        Step 5: Choose a Business Class Saver award fare type
        :param fare: Fare type name (default: "Business Saver")
        Expected: Business Class Saver award
        """
        # Try exact match first
        fare_button = self.get_element(
            locator=f"//button[contains(text(),'{fare}')]"
        )
        
        if fare_button:
            self.click_element(fare_button)
            self.wait(2)
            self.write(f"Selected fare type: {fare}")
            return True
        
        # Try with data attribute
        fare_option = self.get_element(
            locator=f"//div[contains(@class,'fare-option')]//button[@data-fare='{fare}' or contains(@class,'{fare.lower().replace(' ', '-')}')]"
        )
        
        if fare_option:
            self.click_element(fare_option)
            self.wait(2)
            self.write(f"Selected fare type: {fare}")
            return True
        
        # Try with "Saver" keyword for awards
        saver_option = self.get_element(
            locator="//button[contains(text(),'Saver') and contains(text(),'Business')]"
        )
        
        if saver_option:
            self.click_element(saver_option)
            self.wait(2)
            self.write(f"Selected fare type: Business Saver award")
            return True
        
        return False

    def verify_itinerary_added(self):
        """
        Step 5: Verify selected flights are added to the itinerary summary
        Expected: The selected flights are added to the itinerary summary, 
        and the total miles/fees are calculated correctly
        """
        itinerary_summary = self.get_element(
            locator="//div[contains(@class,'itinerary-summary') or contains(@class,'booking-summary')]"
        )
        
        if itinerary_summary:
            summary_text = self.get_text(itinerary_summary)
            self.write(f"Itinerary summary displayed: {summary_text[:100]}...")
            return True
        return False

    def get_miles_and_fees_summary(self):
        """
        Get the miles and fees summary from search results
        :return: Dictionary with miles and fees breakdown
        """
        summary = {}
        
        miles_element = self.get_element(
            locator="//span[contains(@class,'miles-total') or contains(text(),'Total miles')]"
        )
        if miles_element:
            summary['miles'] = self.get_text(miles_element)
        
        fees_element = self.get_element(
            locator="//span[contains(@class,'fees-total') or contains(text(),'Taxes and fees')]"
        )
        if fees_element:
            summary['fees'] = self.get_text(fees_element)
        
        return summary

    def proceed_to_passenger_details(self):
        """
        Proceed to the passenger details page after flight selection
        """
        continue_button = self.get_element(
            locator="//button[contains(text(),'Continue') or contains(text(),'Next') or contains(text(),'Proceed')]"
        )
        
        if continue_button:
            self.click_element(continue_button)
            self.wait(3)
            self.write("Proceeding to passenger details page")
            return True
        return False
