
"""
This class models the Seats Selection Page for Singapore Airlines.
Contains methods to select seats for flight legs.
"""

from core_helpers import Web_App_Helper


class SingaporeAirlinesSeatsPage(Web_App_Helper):
    """
    Page Object for Seats Selection Page
    """

    def start(self):
        """
        Initialize the page
        """
        self.url = "/seats"

    def verify_seat_map_loaded(self):
        """
        Step 7: Verify the graphical seat map loads correctly
        Expected: The graphical seat map loads correctly
        """
        seat_map = self.get_element(
            locator="//div[contains(@class,'seat-map') or contains(@class,'seatmap')]"
        )
        
        if seat_map:
            self.write("Seat map loaded successfully")
            return True
        
        self.write("Warning: Seat map not found", level='warning')
        return False

    def select_window_seat_for_leg(self, leg='outbound'):
        """
        Step 7: Choose a preferred window seat for a specific leg
        :param leg: Flight leg identifier ('outbound' or 'return')
        """
        # Try to find window seats (typically A or F/K columns)
        window_seat = self.get_element(
            locator=f"//div[@data-leg='{leg}' or contains(@class,'{leg}')]//button[contains(@class,'window') and not(contains(@class,'occupied'))]"
        )
        
        if window_seat:
            self.click_element(window_seat)
            self.wait(1)
            seat_number = self.get_text(window_seat)
            self.write(f"Selected window seat for {leg} leg: {seat_number}")
            return True
        
        # Alternative: Select any seat in window position (columns A or K)
        window_positions = ['A', 'K', 'F']
        for position in window_positions:
            seat = self.get_element(
                locator=f"//div[@data-leg='{leg}']//button[contains(@data-seat,'{position}') and not(contains(@class,'occupied'))]"
            )
            if seat:
                self.click_element(seat)
                self.wait(1)
                seat_number = self.get_text(seat) or self.get_attribute(seat, 'data-seat')
                self.write(f"Selected window seat for {leg} leg: {seat_number}")
                return True
        
        return False

    def select_window_seats_both_legs(self):
        """
        Step 7: Choose a preferred window seat for both legs of the journey
        Expected: Selected seats are confirmed, and any associated seat 
        reservation fee is added to the total
        """
        results = {}
        
        # Select outbound window seat
        outbound_result = self.select_window_seat_for_leg('outbound')
        results['outbound'] = outbound_result
        
        # Select return window seat
        return_result = self.select_window_seat_for_leg('return')
        results['return'] = return_result
        
        if outbound_result and return_result:
            self.write("Window seats selected for both legs successfully")
        
        return results

    def get_seat_reservation_fee(self):
        """
        Step 7: Get any associated seat reservation fee
        Expected: Seat reservation fee is added to the total
        :return: Seat fee amount
        """
        seat_fee_element = self.get_element(
            locator="//span[contains(text(),'Seat fee') or contains(text(),'Seat reservation')]/..//span[contains(@class,'amount')]"
        )
        
        if seat_fee_element:
            fee = self.get_text(seat_fee_element)
            self.write(f"Seat reservation fee: {fee}")
            return fee
        
        return "0"

    def verify_seats_confirmed(self):
        """
        Step 7: Verify selected seats are confirmed
        """
        confirmed_seats = self.get_elements(
            locator="//button[contains(@class,'selected') or contains(@class,'confirmed')]"
        )
        
        if confirmed_seats and len(confirmed_seats) >= 2:
            self.write(f"Seats confirmed: {len(confirmed_seats)} seats selected")
            return True
        
        return False

    def confirm_seats(self):
        """
        Step 7: Confirm seat selection and proceed to next step (meals)
        """
        confirm_button = self.get_element(
            locator="//button[contains(text(),'Confirm') or contains(text(),'Continue') or contains(text(),'Save')]"
        )
        
        if confirm_button:
            self.click_element(confirm_button)
            self.wait(3)
            self.write("Confirmed seat selection, proceeding to meals")
            return True
        return False

    def get_selected_seats_info(self):
        """
        Get information about currently selected seats
        :return: List of selected seat numbers
        """
        selected_seats = []
        
        seat_elements = self.get_elements(
            locator="//button[contains(@class,'selected')]"
        )
        
        for seat in seat_elements:
            seat_number = self.get_text(seat) or self.get_attribute(seat, 'data-seat')
            if seat_number:
                selected_seats.append(seat_number)
        
        return selected_seats
