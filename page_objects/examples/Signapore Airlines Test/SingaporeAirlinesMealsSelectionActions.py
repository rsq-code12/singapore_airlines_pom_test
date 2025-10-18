"""
This class models the Meals Selection Page for Singapore Airlines.
Contains methods to select special meals for passengers.
"""

from core_helpers import Web_App_Helper
try:
    from .constants import *
except ImportError:
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    from constants import *


class SingaporeAirlinesMealsPage(Web_App_Helper):
    """
    Page Object for Meals Selection Page
    """

    def start(self):
        """
        Initialize the page
        """
        self.url = "/meals"

    def select_special_meal_for_flight(self, meal_type=None, leg='outbound'):
        """
        Step 8: Choose a special meal (e.g., Low Fat Meal) for a specific flight
        :param meal_type: Type of special meal (default: "Low Fat Meal")
        :param leg: Flight leg identifier ('outbound' or 'return')
        Expected: The special meal selection is confirmed for the passenger and saved to the booking
        """
        if meal_type is None:
            meal_type = MEAL_LOW_FAT
        # Try dropdown selection
        meal_dropdown = self.get_element(
            locator=f"//div[@data-leg='{leg}' or contains(@class,'{leg}')]//select[contains(@name,'meal') or @id='meal-selection']"
        )
        
        if meal_dropdown:
            self.select_dropdown_option(meal_dropdown, meal_type)
            self.wait(WAIT_SHORT)
            self.write(f"Selected '{meal_type}' for {leg} flight")
            return True
        
        # Try button/radio selection
        meal_button = self.get_element(
            locator=f"//div[@data-leg='{leg}']//button[contains(text(),'{meal_type}') or @data-meal='{meal_type}']"
        )
        
        if meal_button:
            self.click_element(meal_button)
            self.wait(WAIT_SHORT)
            self.write(f"Selected '{meal_type}' for {leg} flight")
            return True
        
        # Try with meal code (LFML = Low Fat Meal)
        meal_code = self.get_meal_code(meal_type)
        meal_code_option = self.get_element(
            locator=f"//div[@data-leg='{leg}']//option[@value='{meal_code}' or contains(text(),'{meal_code}')]"
        )
        
        if meal_code_option:
            parent_select = self.get_element(
                locator=f"//div[@data-leg='{leg}']//select[contains(@name,'meal')]"
            )
            if parent_select:
                self.select_dropdown_option(parent_select, meal_code)
                self.write(f"Selected '{meal_type}' ({meal_code}) for {leg} flight")
                return True
        
        return False

    def get_meal_code(self, meal_name):
        """
        Convert meal name to standard IATA meal code
        :param meal_name: Name of the meal
        :return: Meal code
        """
        meal_codes = {
            'Low Fat Meal': 'LFML',
            'Vegetarian': 'VGML',
            'Vegan': 'VGML',
            'Hindu': 'HNML',
            'Muslim': 'MOML',
            'Kosher': 'KSML',
            'Diabetic': 'DBML',
            'Low Salt': 'LSML',
            'Gluten Free': 'GFML'
        }
        return meal_codes.get(meal_name, meal_name)

    def select_special_meal_both_flights(self, meal_type=None):
        """
        Step 8: Choose a special meal for both outbound and return flights
        :param meal_type: Type of special meal (default: "Low Fat Meal")
        Expected: The special meal selection is confirmed for both flights
        """
        if meal_type is None:
            meal_type = MEAL_LOW_FAT
        results = {}
        
        # Select meal for outbound flight
        outbound_result = self.select_special_meal_for_flight(meal_type, 'outbound')
        results['outbound'] = outbound_result
        
        # Select meal for return flight
        return_result = self.select_special_meal_for_flight(meal_type, 'return')
        results['return'] = return_result
        
        if outbound_result and return_result:
            self.write(f"'{meal_type}' selected for both flights successfully")
        
        return results

    def verify_meal_selection_saved(self):
        """
        Step 8: Verify the special meal selection is confirmed and saved to the booking
        """
        confirmation_message = self.get_element(
            locator="//div[contains(@class,'confirmation') or contains(text(),'saved') or contains(text(),'confirmed')]"
        )
        
        if confirmation_message:
            message = self.get_text(confirmation_message)
            self.write(f"Meal selection confirmation: {message}")
            return True
        
        # Check if meals are displayed in summary
        selected_meals = self.get_elements(
            locator="//div[contains(@class,'selected-meal') or contains(@class,'meal-summary')]"
        )
        
        if selected_meals and len(selected_meals) >= 2:
            self.write(f"Meal selection saved: {len(selected_meals)} meals selected")
            return True
        
        return False

    def proceed_to_payment(self):
        """
        Step 8/9: Proceed to the Payment page after meal selection
        """
        continue_button = self.get_element(
            locator="//button[contains(text(),'Continue') or contains(text(),'Next') or contains(text(),'Proceed to payment')]"
        )
        
        if continue_button:
            self.click_element(continue_button)
            self.wait(3)
            self.write("Proceeding to payment page")
            return True
        return False

    def skip_meal_selection(self):
        """
        Skip meal selection if passenger doesn't want special meals
        """
        skip_button = self.get_element(
            locator="//button[contains(text(),'Skip') or contains(text(),'No thanks')]"
        )
        
        if skip_button:
            self.click_element(skip_button)
            self.wait(2)
            self.write("Skipped meal selection")
            return True
        return False
