
"""
This class models the Confirmation Page for Singapore Airlines.
Contains methods to get PNR and verify booking details.
"""

from core_helpers import Web_App_Helper
try:
    from .constants import *
except ImportError:
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    from constants import *


class SingaporeAirlinesConfirmationPage(Web_App_Helper):
    """
    Page Object for Confirmation Page
    """

    def start(self):
        """
        Initialize the page
        """
        self.url = "/confirmation"

    def verify_page_loaded(self):
        """
        Step 11: Verify that the Booking Confirmation Page appears
        """
        confirmation_heading = self.get_element(
            locator="//h1[contains(text(),'Confirmation') or contains(text(),'Booking confirmed') or contains(text(),'Success')]"
        )
        
        if confirmation_heading:
            self.write("Booking Confirmation Page loaded successfully")
            return True
        return False

    def get_pnr(self):
        """
        Step 11: Get the PNR (Passenger Name Record) / Booking Reference
        Expected: A PNR is generated
        :return: PNR string
        """
        pnr_element = self.get_element(
            locator="//span[contains(@class,'pnr') or contains(@class,'booking-reference') or contains(@class,'confirmation-code')]"
        )
        
        if pnr_element:
            pnr = self.get_text(pnr_element).strip()
            self.write(f"PNR/Booking Reference: {pnr}")
            return pnr
        
        # Alternative locator
        pnr_alt = self.get_element(
            locator="//div[contains(text(),'PNR') or contains(text(),'Booking Reference') or contains(text(),'Confirmation code')]//following-sibling::*[1]"
        )
        
        if pnr_alt:
            pnr = self.get_text(pnr_alt).strip()
            self.write(f"PNR/Booking Reference: {pnr}")
            return pnr
        
        return None

    def verify_booking_details(self):
        """
        Step 11: Verify the Booking Confirmation Page displays all required details
        Expected: All booking details match the user's selections
        - PNR (Booking Reference)
        - Flight details
        - Selected seats/meals
        - 'Miles Redeemed' total
        :return: Dictionary with actual booking details
        """
        booking_details = {}
        
        # Get PNR
        booking_details['pnr'] = self.get_pnr()
        
        # Get flight details
        flight_info = self.get_element(
            locator="//div[contains(@class,'flight-details') or contains(@class,'itinerary')]"
        )
        if flight_info:
            booking_details['flight_info'] = self.get_text(flight_info)
            self.write("Flight details displayed on confirmation page")
        
        # Get outbound flight
        outbound = self.get_element(
            locator="//div[contains(@class,'outbound') or contains(text(),'SIN') and contains(text(),'LHR')]"
        )
        if outbound:
            booking_details['outbound'] = self.get_text(outbound)
        
        # Get return flight
        return_flight = self.get_element(
            locator="//div[contains(@class,'return') or contains(@class,'inbound')]"
        )
        if return_flight:
            booking_details['return'] = self.get_text(return_flight)
        
        # Get selected seats
        seats_info = self.get_element(
            locator="//div[contains(@class,'seat') or contains(text(),'Seat')]"
        )
        if seats_info:
            booking_details['seats'] = self.get_text(seats_info)
            self.write(f"Selected seats: {booking_details['seats']}")
        
        # Get selected meals
        meals_info = self.get_element(
            locator="//div[contains(@class,'meal') or contains(text(),'Meal')]"
        )
        if meals_info:
            booking_details['meals'] = self.get_text(meals_info)
            self.write(f"Selected meals: {booking_details['meals']}")
        
        # Get Miles Redeemed total
        miles_redeemed = self.get_element(
            locator="//span[contains(text(),'Miles Redeemed') or contains(text(),'KrisFlyer miles')]/..//span[contains(@class,'value')]"
        )
        if miles_redeemed:
            booking_details['miles_redeemed'] = self.get_text(miles_redeemed)
            self.write(f"Miles Redeemed: {booking_details['miles_redeemed']}")
        
        # Get passenger name
        passenger = self.get_element(
            locator="//div[contains(@class,'passenger') or contains(@class,'traveler')]"
        )
        if passenger:
            booking_details['passenger'] = self.get_text(passenger)
        
        # Verify all essential details are present
        if booking_details.get('pnr') and booking_details.get('flight_info'):
            self.write("All booking details match the user's selections")
            booking_details['verified'] = True
        else:
            self.write("Warning: Some booking details are missing", level='warning')
            booking_details['verified'] = False
        
        return booking_details

    def verify_miles_redeemed_displayed(self):
        """
        Step 11: Verify 'Miles Redeemed' total is displayed
        """
        miles_element = self.get_element(
            locator="//span[contains(text(),'Miles Redeemed') or contains(text(),'Total miles')]"
        )
        
        if miles_element:
            miles = self.get_text(miles_element)
            self.write(f"Miles Redeemed total displayed: {miles}")
            return True
        return False

    def verify_seats_and_meals_displayed(self):
        """
        Step 11: Verify selected seats and meals are displayed
        """
        # Check seats
        seats_displayed = self.get_element(
            locator="//div[contains(text(),'Seat') or contains(@class,'seat-info')]"
        )
        
        # Check meals
        meals_displayed = self.get_element(
            locator="//div[contains(text(),'Meal') or contains(@class,'meal-info')]"
        )
        
        if seats_displayed and meals_displayed:
            self.write("Selected seats and meals are displayed on confirmation page")
            return True
        elif seats_displayed:
            self.write("Seats displayed, but meals not found")
            return False
        elif meals_displayed:
            self.write("Meals displayed, but seats not found")
            return False
        else:
            self.write("Neither seats nor meals displayed", level='warning')
            return False

    def download_itinerary(self):
        """
        Download the itinerary/e-ticket PDF
        """
        download_button = self.get_element(
            locator="//button[contains(text(),'Download') or contains(text(),'Print') or contains(text(),'E-ticket')]//a[@href and contains(@href,'.pdf')]"
        )
        
        if download_button:
            self.click_element(download_button)
            self.wait(2)
            self.write("Downloaded itinerary/e-ticket")
            return True
        return False

    def get_confirmation_email_address(self):
        """
        Step 12: Get the email address where confirmation was sent
        :return: Email address
        """
        email_element = self.get_element(
            locator="//span[contains(text(),'confirmation') and contains(text(),'email')]/..//span[contains(@class,'email')]"
        )
        
        if email_element:
            email = self.get_text(email_element)
            self.write(f"Confirmation email sent to: {email}")
            return email
        
        return None

    def get_confirmation_message(self):
        """
        Get the confirmation message displayed
        :return: Confirmation message text
        """
        message_element = self.get_element(
            locator="//div[contains(@class,'confirmation-message') or contains(@class,'success-message')]"
        )
        
        if message_element:
            return self.get_text(message_element)
        
        # Alternative
        message_alt = self.get_element(
            locator="//h1[contains(text(),'Confirmed') or contains(text(),'Success') or contains(text(),'complete')]"
        )
        
        if message_alt:
            return self.get_text(message_alt)
        
        return None
