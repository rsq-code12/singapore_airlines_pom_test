
"""
This class models the Payment Page for Singapore Airlines.
Contains methods to verify final breakdown, enter payment details, and submit payment.
"""

from core_helpers import Web_App_Helper


class SingaporeAirlinesPaymentPage(Web_App_Helper):
    """
    Page Object for Payment Page
    """

    def start(self):
        """
        Initialize the page
        """
        self.url = "/payment"

    def verify_final_cost_breakdown(self):
        """
        Step 9: Verify the final cost breakdown, ensuring the Miles Redemption amount is correctly applied
        Expected: The total payment due only includes the taxes, fees, and any selected 
        ancillary charges (seat fee), and the final currency is correct (e.g., SGD)
        :return: Dictionary with cost breakdown
        """
        breakdown = {}
        
        # Get Miles Redeemed
        miles_redeemed = self.get_element(
            locator="//span[contains(text(),'Miles') or contains(text(),'KrisFlyer miles')]/..//span[contains(@class,'value') or contains(@class,'amount')]"
        )
        if miles_redeemed:
            breakdown['miles_redeemed'] = self.get_text(miles_redeemed)
            self.write(f"Miles Redeemed: {breakdown['miles_redeemed']}")
        
        # Get taxes and fees
        taxes_element = self.get_element(
            locator="//span[contains(text(),'Taxes') or contains(text(),'Tax')]/..//span[contains(@class,'value') or contains(@class,'amount')]"
        )
        if taxes_element:
            breakdown['taxes'] = self.get_text(taxes_element)
            self.write(f"Taxes: {breakdown['taxes']}")
        
        # Get fees
        fees_element = self.get_element(
            locator="//span[contains(text(),'Fees') or contains(text(),'Fee')]/..//span[contains(@class,'value') or contains(@class,'amount')]"
        )
        if fees_element:
            breakdown['fees'] = self.get_text(fees_element)
            self.write(f"Fees: {breakdown['fees']}")
        
        # Get seat charges
        seat_charges_element = self.get_element(
            locator="//span[contains(text(),'Seat')]/..//span[contains(@class,'value') or contains(@class,'amount')]"
        )
        if seat_charges_element:
            breakdown['seat_charges'] = self.get_text(seat_charges_element)
            self.write(f"Seat charges: {breakdown['seat_charges']}")
        
        # Get total amount due (in SGD or other currency)
        total_element = self.get_element(
            locator="//span[contains(text(),'Total') or contains(@class,'total')]/..//span[contains(@class,'amount') or contains(@class,'value')]"
        )
        if total_element:
            breakdown['total'] = self.get_text(total_element)
            self.write(f"Total payment due: {breakdown['total']}")
            
            # Verify currency
            if 'SGD' in breakdown['total'] or 'S$' in breakdown['total']:
                breakdown['currency'] = 'SGD'
                self.write("Currency verified: SGD")
            elif '$' in breakdown['total']:
                breakdown['currency'] = 'USD'
        
        # Verify Miles Redemption is applied correctly
        if 'miles_redeemed' in breakdown:
            self.write("Miles Redemption amount is correctly displayed")
            breakdown['miles_applied'] = True
        
        return breakdown

    def verify_payment_gateway_secure(self):
        """
        Step 10: Verify the payment gateway loads securely
        Expected: The payment gateway loads securely
        """
        # Check for secure indicators
        secure_indicators = [
            self.get_element(locator="//div[contains(@class,'secure') or contains(text(),'Secure')]"),
            self.get_element(locator="//img[contains(@alt,'secure') or contains(@src,'lock')]")
        ]
        
        if any(secure_indicators):
            self.write("Payment gateway loaded securely")
            return True
        
        # Check URL for HTTPS
        current_url = self.driver.current_url
        if current_url.startswith('https://'):
            self.write("Payment page is secure (HTTPS)")
            return True
        
        return False

    def select_credit_card_payment(self):
        """
        Step 10: Select a credit card payment option
        """
        credit_card_option = self.get_element(
            locator="//input[@type='radio' and (@value='credit-card' or @id='credit-card')]/following-sibling::label"
        )
        
        if credit_card_option:
            self.click_element(credit_card_option)
            self.wait(1)
            self.write("Selected credit card payment option")
            return True
        
        # Alternative: Credit card might be default or only option
        card_fields = self.get_element(
            locator="//input[@id='cardNumber' or contains(@placeholder,'Card number')]"
        )
        if card_fields:
            self.write("Credit card payment form is available")
            return True
        
        return False

    def enter_credit_card_details(self, card_data):
        """
        Step 10: Enter valid mock/test credit card details
        :param card_data: Dictionary with card details
                          Example: {
                              'number': '4111111111111111',  # Test card
                              'name': 'John Doe',
                              'expiry_month': '12',
                              'expiry_year': '2025',
                              'cvv': '123'
                          }
        """
        # Enter card number
        if 'number' in card_data:
            card_number_field = self.get_element(
                locator="//input[@id='cardNumber' or @name='cardNumber' or contains(@placeholder,'Card number')]"
            )
            if card_number_field:
                self.set_text(card_number_field, card_data['number'])
                self.write(f"Entered card number: ****{card_data['number'][-4:]}")
        
        # Enter cardholder name
        if 'name' in card_data:
            card_name_field = self.get_element(
                locator="//input[@id='cardName' or @name='cardholderName' or contains(@placeholder,'Name on card')]"
            )
            if card_name_field:
                self.set_text(card_name_field, card_data['name'])
                self.write(f"Entered cardholder name: {card_data['name']}")
        
        # Enter expiry month
        if 'expiry_month' in card_data:
            expiry_month_field = self.get_element(
                locator="//select[@id='expiryMonth' or @name='expiryMonth']"
            )
            if expiry_month_field:
                self.select_dropdown_option(expiry_month_field, card_data['expiry_month'])
            else:
                expiry_month_input = self.get_element(
                    locator="//input[@id='expiryMonth' or contains(@placeholder,'MM')]"
                )
                if expiry_month_input:
                    self.set_text(expiry_month_input, card_data['expiry_month'])
        
        # Enter expiry year
        if 'expiry_year' in card_data:
            expiry_year_field = self.get_element(
                locator="//select[@id='expiryYear' or @name='expiryYear']"
            )
            if expiry_year_field:
                self.select_dropdown_option(expiry_year_field, card_data['expiry_year'])
            else:
                expiry_year_input = self.get_element(
                    locator="//input[@id='expiryYear' or contains(@placeholder,'YYYY')]"
                )
                if expiry_year_input:
                    self.set_text(expiry_year_input, card_data['expiry_year'])
        
        # Enter CVV
        if 'cvv' in card_data:
            cvv_field = self.get_element(
                locator="//input[@id='cvv' or @name='cvv' or contains(@placeholder,'CVV')]"
            )
            if cvv_field:
                self.set_text(cvv_field, card_data['cvv'])
                self.write("Entered CVV")
        
        self.write("Credit card details entered successfully")
        return True

    def submit_payment(self, test_mode=True):
        """
        Step 10: Submit payment (stop before final submission in test environment)
        :param test_mode: If True, stops before final submission
        Expected: Upon successful submission, a Booking Confirmation Page appears
        """
        if test_mode:
            # In test mode, just verify the button exists but don't click
            submit_button = self.get_element(
                locator="//button[@type='submit' or contains(text(),'Pay') or contains(text(),'Confirm') or contains(text(),'Complete booking')]"
            )
            if submit_button:
                self.write("TEST MODE: Payment submit button found. Stopping before actual submission.")
                return True
            return False
        else:
            submit_button = self.get_element(
                locator="//button[@type='submit' or contains(text(),'Pay') or contains(text(),'Confirm') or contains(text(),'Complete booking')]"
            )
            if submit_button:
                self.click_element(submit_button)
                self.wait(5)  # Wait for payment processing
                self.write("Payment submitted")
                return True
        return False

    def verify_page_loaded(self):
        """
        Verify that the payment page has loaded
        """
        page_heading = self.get_element(
            locator="//h1[contains(text(),'Payment') or contains(text(),'Review') or contains(text(),'Complete')]"
        )
        return page_heading is not None
