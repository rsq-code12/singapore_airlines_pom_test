"""
Manual Testing Script for Singapore Airlines POMs
Keeps browser open for manual interaction and testing
"""

import pytest
import os
import sys
import time

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Add Singapore Airlines test path
singapore_airlines_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 
                                      'page_objects', 'examples', 'Signapore Airlines Test')
sys.path.append(singapore_airlines_path)

from SingaporeAirlinesHomePageActions import SingaporeAirlinesHomePage
from SingaporeAirlinesFlightSelectionPageActions import SingaporeAirlinesSearchResultsPage
from SingaporeAirlinesPassengerDetailsPageActions import SingaporeAirlinesPassengerDetailsPage
from SingaporeAirlinesSeatsSelectionPage import SingaporeAirlinesSeatsPage
from SingaporeAirlinesMealsSelectionActions import SingaporeAirlinesMealsPage
from SingaporeAirlinesPaymentPageActions import SingaporeAirlinesPaymentPage
from SingaporeAirlinesBookingConfirmationPage import SingaporeAirlinesConfirmationPage
from constants import *
from config import TestConfig


@pytest.mark.GUI
class TestSingaporeAirlinesManual:
    """
    Manual testing class - keeps browser open for manual interaction
    """

    @pytest.fixture(autouse=True)
    def setup(self, test_obj):
        """
        Setup fixture - initialize page objects and keep browser open
        """
        self.test_obj = test_obj
        
        # Get the path to our local mock HTML file
        mock_html_path = os.path.join(os.path.dirname(__file__), 'test_data', 'singapore_airlines_mock.html')
        self.base_url = f"file://{mock_html_path}"

        # Initialize page objects
        self.home_page = SingaporeAirlinesHomePage(base_url=self.base_url)
        self.search_results_page = SingaporeAirlinesSearchResultsPage(base_url=self.base_url)
        self.passenger_details_page = SingaporeAirlinesPassengerDetailsPage(base_url=self.base_url)
        self.seats_page = SingaporeAirlinesSeatsPage(base_url=self.base_url)
        self.meals_page = SingaporeAirlinesMealsPage(base_url=self.base_url)
        self.payment_page = SingaporeAirlinesPaymentPage(base_url=self.base_url)
        self.confirmation_page = SingaporeAirlinesConfirmationPage(base_url=self.base_url)
        
        # Share the driver from test_obj with all page objects
        for page in [self.home_page, self.search_results_page, self.passenger_details_page, 
                    self.seats_page, self.meals_page, self.payment_page, self.confirmation_page]:
            page.driver = self.test_obj.driver

    def test_manual_browser_interaction(self):
        """
        Opens browser and keeps it open for manual testing
        You can manually interact with the page while this test runs
        """
        print("\n" + "="*80)
        print("🌐 MANUAL TESTING MODE - Browser will stay open for manual interaction")
        print("="*80)
        
        # Navigate to the mock page
        self.home_page.driver.get(self.base_url)
        print(f"✅ Browser opened at: {self.base_url}")
        print("\n📋 Available sections to test manually:")
        print("   1. Flight Search Form")
        print("   2. Passenger Details (click 'Show Passenger Details' button)")
        print("   3. Seat Selection (click 'Show Seat Selection' button)")
        print("   4. Meal Selection (click 'Show Meal Selection' button)")
        print("   5. Payment Form (click 'Show Payment Form' button)")
        print("   6. Booking Confirmation (click 'Show Confirmation' button)")
        
        print("\n🎯 Instructions:")
        print("   - The browser will stay open for 5 minutes")
        print("   - You can manually fill forms, click buttons, and test functionality")
        print("   - All page objects are initialized and ready to use")
        print("   - Press Ctrl+C in terminal to close browser early")
        
        try:
            # Keep browser open for 5 minutes (300 seconds)
            print(f"\n⏰ Browser will stay open for 5 minutes...")
            print("   You can now manually test the page!")
            
            for remaining in range(300, 0, -30):
                minutes = remaining // 60
                seconds = remaining % 60
                print(f"   ⏱️  Time remaining: {minutes}:{seconds:02d}")
                time.sleep(30)
                
        except KeyboardInterrupt:
            print("\n\n🛑 Manual testing interrupted by user")
        
        print("\n✅ Manual testing session completed")

    def test_semi_automated_with_pauses(self):
        """
        Semi-automated test with pauses for manual verification
        """
        print("\n" + "="*80)
        print("🔄 SEMI-AUTOMATED MODE - Automated actions with manual verification pauses")
        print("="*80)
        
        # Navigate to the mock page
        self.home_page.driver.get(self.base_url)
        print("✅ Step 1: Navigated to Singapore Airlines mock page")
        
        input("\n⏸️  Press Enter to continue to flight search...")
        
        # Automated flight search
        departure_input = self.home_page.driver.find_element("id", "departure-date")
        departure_input.clear()
        departure_input.send_keys("2024-06-15")
        
        return_input = self.home_page.driver.find_element("id", "return-date")
        return_input.clear()
        return_input.send_keys("2024-06-22")
        
        print("✅ Step 2: Automatically filled flight dates")
        print("   📅 Departure: 2024-06-15")
        print("   📅 Return: 2024-06-22")
        
        input("\n⏸️  Verify the dates are correct, then press Enter to continue...")
        
        # Show passenger details section
        self.home_page.driver.execute_script("document.getElementById('passenger-details').style.display = 'block';")
        print("✅ Step 3: Displayed passenger details section")
        
        input("\n⏸️  You can now manually fill passenger details. Press Enter when done...")
        
        # Show payment section
        self.home_page.driver.execute_script("document.getElementById('payment-section').style.display = 'block';")
        print("✅ Step 4: Displayed payment section")
        
        input("\n⏸️  You can now manually fill payment details. Press Enter when done...")
        
        print("\n🎉 Semi-automated test completed!")
        print("   You successfully tested both automated and manual interactions!")

    def test_open_real_singapore_airlines(self):
        """
        Opens the real Singapore Airlines website for manual testing
        """
        print("\n" + "="*80)
        print("🌍 REAL WEBSITE MODE - Opening actual Singapore Airlines website")
        print("="*80)
        
        # Navigate to real Singapore Airlines website
        real_url = "https://www.singaporeair.com"
        self.home_page.driver.get(real_url)
        print(f"✅ Browser opened at: {real_url}")
        
        print("\n🎯 Instructions:")
        print("   - You can now manually test the real Singapore Airlines website")
        print("   - Try booking a flight manually")
        print("   - Compare with your page object locators")
        print("   - Browser will stay open for 10 minutes")
        
        try:
            # Keep browser open for 10 minutes
            print(f"\n⏰ Browser will stay open for 10 minutes...")
            
            for remaining in range(600, 0, -60):
                minutes = remaining // 60
                print(f"   ⏱️  Time remaining: {minutes} minutes")
                time.sleep(60)
                
        except KeyboardInterrupt:
            print("\n\n🛑 Manual testing interrupted by user")
        
        print("\n✅ Real website testing session completed")


if __name__ == '__main__':
    # Run specific test for manual interaction
    pytest.main([__file__ + "::TestSingaporeAirlinesManual::test_manual_browser_interaction", '-v', '-s'])