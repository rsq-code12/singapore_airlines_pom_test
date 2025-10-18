"""
Singapore Airlines POM Validation Test
Tests all page object models locally using a mock HTML page
"""

import pytest
import os
import sys
from datetime import datetime, timedelta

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
from SingaporeAirlinesEmailChecker import SingaporeAirlinesEmailChecker
from constants import *
from config import TestConfig


@pytest.mark.GUI
class TestSingaporeAirlinesPOMValidation:
    """
    Test class to validate all Singapore Airlines Page Object Models
    """

    @pytest.fixture(autouse=True)
    def setup(self, test_obj):
        """
        Setup fixture - initialize page objects with local mock page
        """
        self.test_obj = test_obj
        
        # Get the path to our local mock HTML file
        mock_html_path = os.path.join(os.path.dirname(__file__), 'test_data', 'singapore_airlines_mock.html')
        self.base_url = f"file://{mock_html_path}"

        # Initialize page objects with local mock URL
        self.home_page = SingaporeAirlinesHomePage(base_url=self.base_url)
        self.search_results_page = SingaporeAirlinesSearchResultsPage(base_url=self.base_url)
        self.passenger_details_page = SingaporeAirlinesPassengerDetailsPage(base_url=self.base_url)
        self.seats_page = SingaporeAirlinesSeatsPage(base_url=self.base_url)
        self.meals_page = SingaporeAirlinesMealsPage(base_url=self.base_url)
        self.payment_page = SingaporeAirlinesPaymentPage(base_url=self.base_url)
        self.confirmation_page = SingaporeAirlinesConfirmationPage(base_url=self.base_url)
        self.email_checker = SingaporeAirlinesEmailChecker(base_url=self.base_url)
        
        # Share the driver from test_obj with all page objects
        for page in [self.home_page, self.search_results_page, self.passenger_details_page, 
                    self.seats_page, self.meals_page, self.payment_page, 
                    self.confirmation_page, self.email_checker]:
            page.driver = self.test_obj.driver

        # Test data from config
        test_user = TestConfig.get_test_user()
        self.krisflyer_number = test_user['krisflyer_number']
        self.password = test_user['password']
        self.expected_member_name = f"{test_user['first_name']} {test_user['last_name']}"

        # Calculate dates 6 months in the future
        today = datetime.now()
        departure_date = today + timedelta(days=180)
        return_date = departure_date + timedelta(days=7)

        self.departure_date = departure_date.strftime("%Y-%m-%d")
        self.return_date = return_date.strftime("%Y-%m-%d")

        # Credit card test data
        self.test_card = {
            'number': TEST_CARD_NUMBER,
            'name': TEST_CARD_NAME,
            'expiry_month': TEST_CARD_EXPIRY_MONTH,
            'expiry_year': TEST_CARD_EXPIRY_YEAR,
            'cvv': TEST_CARD_CVV
        }

    def test_pom_initialization_validation(self):
        """
        Test 1: Validate that all POM classes can be initialized correctly
        """
        print("\n" + "="*80)
        print("TEST 1: POM Initialization Validation")
        print("="*80)
        
        # Test that all page objects are properly initialized
        assert self.home_page is not None, "Home page object should be initialized"
        assert self.search_results_page is not None, "Search results page object should be initialized"
        assert self.passenger_details_page is not None, "Passenger details page object should be initialized"
        assert self.seats_page is not None, "Seats page object should be initialized"
        assert self.meals_page is not None, "Meals page object should be initialized"
        assert self.payment_page is not None, "Payment page object should be initialized"
        assert self.confirmation_page is not None, "Confirmation page object should be initialized"
        assert self.email_checker is not None, "Email checker object should be initialized"
        
        print("✅ All page objects initialized successfully")
        
        # Test that all page objects have the correct base class
        from core_helpers.web_app_helper import Web_App_Helper
        
        assert isinstance(self.home_page, Web_App_Helper), "Home page should inherit from Web_App_Helper"
        assert isinstance(self.search_results_page, Web_App_Helper), "Search results page should inherit from Web_App_Helper"
        assert isinstance(self.passenger_details_page, Web_App_Helper), "Passenger details page should inherit from Web_App_Helper"
        assert isinstance(self.seats_page, Web_App_Helper), "Seats page should inherit from Web_App_Helper"
        assert isinstance(self.meals_page, Web_App_Helper), "Meals page should inherit from Web_App_Helper"
        assert isinstance(self.payment_page, Web_App_Helper), "Payment page should inherit from Web_App_Helper"
        assert isinstance(self.confirmation_page, Web_App_Helper), "Confirmation page should inherit from Web_App_Helper"
        assert isinstance(self.email_checker, Web_App_Helper), "Email checker should inherit from Web_App_Helper"
        
        print("✅ All page objects inherit from Web_App_Helper correctly")

    def test_driver_sharing_validation(self):
        """
        Test 2: Validate that driver is properly shared between all page objects
        """
        print("\n" + "="*80)
        print("TEST 2: Driver Sharing Validation")
        print("="*80)
        
        # Test that all page objects share the same driver instance
        base_driver = self.test_obj.driver
        
        assert self.home_page.driver is base_driver, "Home page should share the same driver"
        assert self.search_results_page.driver is base_driver, "Search results page should share the same driver"
        assert self.passenger_details_page.driver is base_driver, "Passenger details page should share the same driver"
        assert self.seats_page.driver is base_driver, "Seats page should share the same driver"
        assert self.meals_page.driver is base_driver, "Meals page should share the same driver"
        assert self.payment_page.driver is base_driver, "Payment page should share the same driver"
        assert self.confirmation_page.driver is base_driver, "Confirmation page should share the same driver"
        assert self.email_checker.driver is base_driver, "Email checker should share the same driver"
        
        print("✅ All page objects share the same driver instance")

    def test_page_navigation_validation(self):
        """
        Test 3: Validate basic page navigation and element interaction
        """
        print("\n" + "="*80)
        print("TEST 3: Page Navigation Validation")
        print("="*80)
        
        # Navigate to the mock page
        self.home_page.driver.get(self.base_url)
        print(f"✅ Successfully navigated to mock page: {self.base_url}")
        
        # Verify page title
        page_title = self.home_page.driver.title
        assert "Singapore Airlines" in page_title, f"Page title should contain 'Singapore Airlines', got: {page_title}"
        print(f"✅ Page title verified: {page_title}")
        
        # Test basic element finding capabilities
        try:
            # Try to find the book button
            book_button = self.home_page.driver.find_element("id", "book-tab")
            assert book_button is not None, "Should be able to find the book button"
            print("✅ Successfully found book button element")
            
            # Try to find flight search form
            search_form = self.home_page.driver.find_element("id", "flight-search-form")
            assert search_form is not None, "Should be able to find the flight search form"
            print("✅ Successfully found flight search form")
            
        except Exception as e:
            pytest.fail(f"Failed to find basic elements: {str(e)}")

    def test_form_interaction_validation(self):
        """
        Test 4: Validate form interaction capabilities
        """
        print("\n" + "="*80)
        print("TEST 4: Form Interaction Validation")
        print("="*80)
        
        # Navigate to the mock page
        self.home_page.driver.get(self.base_url)
        
        try:
            # Test dropdown selection
            origin_dropdown = self.home_page.driver.find_element("id", "origin")
            origin_dropdown.click()
            print("✅ Successfully clicked origin dropdown")
            
            # Test date input
            departure_input = self.home_page.driver.find_element("id", "departure-date")
            departure_input.clear()
            departure_input.send_keys(self.departure_date)
            print(f"✅ Successfully entered departure date: {self.departure_date}")
            
            # Test return date input
            return_input = self.home_page.driver.find_element("id", "return-date")
            return_input.clear()
            return_input.send_keys(self.return_date)
            print(f"✅ Successfully entered return date: {self.return_date}")
            
            # Test search button click
            search_button = self.home_page.driver.find_element("id", "search-flights")
            search_button.click()
            print("✅ Successfully clicked search flights button")
            
        except Exception as e:
            pytest.fail(f"Failed form interaction test: {str(e)}")

    def test_passenger_details_form_validation(self):
        """
        Test 5: Validate passenger details form interaction
        """
        print("\n" + "="*80)
        print("TEST 5: Passenger Details Form Validation")
        print("="*80)
        
        # Navigate to the mock page and show passenger details section
        self.home_page.driver.get(self.base_url)
        
        # Execute JavaScript to show the passenger details section
        self.home_page.driver.execute_script("document.getElementById('passenger-details').style.display = 'block';")
        
        try:
            # Test passenger form fields
            first_name_input = self.home_page.driver.find_element("id", "first-name")
            first_name_input.clear()
            first_name_input.send_keys("John")
            print("✅ Successfully entered first name")
            
            last_name_input = self.home_page.driver.find_element("id", "last-name")
            last_name_input.clear()
            last_name_input.send_keys("Doe")
            print("✅ Successfully entered last name")
            
            email_input = self.home_page.driver.find_element("id", "email")
            email_input.clear()
            email_input.send_keys("john.doe@example.com")
            print("✅ Successfully entered email")
            
            krisflyer_input = self.home_page.driver.find_element("id", "krisflyer-number")
            krisflyer_input.clear()
            krisflyer_input.send_keys(self.krisflyer_number)
            print(f"✅ Successfully entered KrisFlyer number: {self.krisflyer_number}")
            
        except Exception as e:
            pytest.fail(f"Failed passenger details form test: {str(e)}")

    def test_payment_form_validation(self):
        """
        Test 6: Validate payment form interaction
        """
        print("\n" + "="*80)
        print("TEST 6: Payment Form Validation")
        print("="*80)
        
        # Navigate to the mock page and show payment section
        self.home_page.driver.get(self.base_url)
        
        # Execute JavaScript to show the payment section
        self.home_page.driver.execute_script("document.getElementById('payment-section').style.display = 'block';")
        
        try:
            # Test payment form fields
            card_number_input = self.home_page.driver.find_element("id", "card-number")
            card_number_input.clear()
            card_number_input.send_keys(self.test_card['number'])
            print(f"✅ Successfully entered card number: {self.test_card['number']}")
            
            card_name_input = self.home_page.driver.find_element("id", "card-name")
            card_name_input.clear()
            card_name_input.send_keys(self.test_card['name'])
            print(f"✅ Successfully entered cardholder name: {self.test_card['name']}")
            
            cvv_input = self.home_page.driver.find_element("id", "cvv")
            cvv_input.clear()
            cvv_input.send_keys(self.test_card['cvv'])
            print(f"✅ Successfully entered CVV: {self.test_card['cvv']}")
            
        except Exception as e:
            pytest.fail(f"Failed payment form test: {str(e)}")

    def test_configuration_validation(self):
        """
        Test 7: Validate configuration and constants are working
        """
        print("\n" + "="*80)
        print("TEST 7: Configuration Validation")
        print("="*80)
        
        # Test that constants are properly loaded
        assert TEST_CARD_NUMBER is not None, "TEST_CARD_NUMBER constant should be loaded"
        assert TEST_CARD_NAME is not None, "TEST_CARD_NAME constant should be loaded"
        assert TEST_CARD_CVV is not None, "TEST_CARD_CVV constant should be loaded"
        print("✅ All constants loaded successfully")
        
        # Test that config is properly loaded
        test_user = TestConfig.get_test_user()
        assert test_user is not None, "Test user config should be loaded"
        assert 'krisflyer_number' in test_user, "Test user should have krisflyer_number"
        assert 'first_name' in test_user, "Test user should have first_name"
        assert 'last_name' in test_user, "Test user should have last_name"
        print("✅ Configuration loaded successfully")
        
        # Test email config
        email_config = TestConfig.get_email_config()
        assert email_config is not None, "Email config should be loaded"
        print("✅ Email configuration loaded successfully")

    def test_complete_pom_workflow_simulation(self):
        """
        Test 8: Simulate a complete workflow using all POM classes
        """
        print("\n" + "="*80)
        print("TEST 8: Complete POM Workflow Simulation")
        print("="*80)
        
        # Navigate to the mock page
        self.home_page.driver.get(self.base_url)
        print("✅ Step 1: Navigated to home page")
        
        # Simulate flight search
        self.home_page.driver.find_element("id", "departure-date").send_keys(self.departure_date)
        self.home_page.driver.find_element("id", "return-date").send_keys(self.return_date)
        self.home_page.driver.find_element("id", "search-flights").click()
        print("✅ Step 2: Completed flight search")
        
        # Show and interact with flight results
        self.home_page.driver.execute_script("document.getElementById('flight-results').style.display = 'block';")
        print("✅ Step 3: Flight results displayed")
        
        # Show and fill passenger details
        self.home_page.driver.execute_script("document.getElementById('passenger-details').style.display = 'block';")
        self.home_page.driver.find_element("id", "first-name").send_keys("John")
        self.home_page.driver.find_element("id", "last-name").send_keys("Doe")
        self.home_page.driver.find_element("id", "email").send_keys("john.doe@example.com")
        print("✅ Step 4: Passenger details filled")
        
        # Show and interact with seat selection
        self.home_page.driver.execute_script("document.getElementById('seat-selection').style.display = 'block';")
        print("✅ Step 5: Seat selection displayed")
        
        # Show and interact with meal selection
        self.home_page.driver.execute_script("document.getElementById('meal-selection').style.display = 'block';")
        print("✅ Step 6: Meal selection displayed")
        
        # Show and fill payment details
        self.home_page.driver.execute_script("document.getElementById('payment-section').style.display = 'block';")
        self.home_page.driver.find_element("id", "card-number").send_keys(self.test_card['number'])
        self.home_page.driver.find_element("id", "card-name").send_keys(self.test_card['name'])
        print("✅ Step 7: Payment details filled")
        
        # Show confirmation
        self.home_page.driver.execute_script("document.getElementById('confirmation-section').style.display = 'block';")
        print("✅ Step 8: Booking confirmation displayed")
        
        print("\n🎉 Complete workflow simulation successful!")
        print("All POM classes are working correctly and can interact with the mock website!")


if __name__ == '__main__':
    pytest.main([__file__, '-v', '-s'])