"""
Email Checker Utility for Singapore Airlines booking confirmations.
Contains methods to check email for booking confirmations.
"""

from core_helpers import Web_App_Helper
import time
import re
try:
    from .constants import *
except ImportError:
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    from constants import *


class SingaporeAirlinesEmailChecker(Web_App_Helper):
    """
    Utility class for checking Singapore Airlines confirmation emails
    """

    def start(self):
        """
        Initialize the email checker
        """
        self.email_service = 'mock'  # Default to mock service
        self.inbox_url = None

    def start(self):
        """
        Initialize the email checker
        """
        pass

    def check_email_for_confirmation(self, email_address, pnr=None, max_wait=60):
        """
        Step 12: Verify that a confirmation email is automatically sent
        Expected: Email is received with the booking confirmation, e-ticket attached, 
        and a clear summary of the miles redeemed
        
        :param email_address: Registered KrisFlyer email address
        :param pnr: Expected PNR in the email (optional)
        :param max_wait: Maximum time to wait for email (in seconds)
        :return: Dictionary with email details if found, None otherwise
        """
        try:
            self.write(f"Checking email for booking confirmation at: {email_address}")
            
            if not email_address:
                raise ValueError("Email address cannot be empty")
            
            if self.email_service == 'mock':
                return self._mock_email_check(pnr)
            elif self.email_service == 'mailinator':
                return self._check_mailinator(email_address, pnr, max_wait)
            elif self.email_service == 'mailtrap':
                return self._check_mailtrap(email_address, pnr, max_wait)
            else:
                self.write(f"Unsupported email service: {self.email_service}")
                return None
                
        except ValueError as e:
            self.write(f"Email validation error: {str(e)}")
            return None
        except Exception as e:
            self.write(f"Error checking email: {str(e)}")
            return None

    def _mock_email_check(self, pnr):
        """
        Mock email checker for testing (simulates successful email receipt)
        Step 12 verification in test mode
        :param pnr: PNR to include in mock response
        """
        mock_email = {
            'found': True,
            'pnr': pnr,
            'subject': f'Singapore Airlines - Booking Confirmation {pnr}',
            'body': f"""
            Dear KrisFlyer Member,
            
            Your booking has been confirmed.
            
            Booking Reference: {pnr}
            Route: Singapore ({AIRPORT_SINGAPORE}) to London ({AIRPORT_LONDON_HEATHROW}) - {TRIP_TYPE_ROUND}
            Cabin: {CABIN_CLASS_BUSINESS}
            
            Miles Redeemed: 100,000 KrisFlyer miles
            Taxes and Fees: {CURRENCY_SGD} 250.00
            
            Your e-ticket is attached to this email.
            
            Selected Seats: Window seats for both flights
            Special Meals: Low Fat Meal for both flights
            
            Thank you for flying with Singapore Airlines.
            """,
            'has_eticket_attachment': True,
            'miles_redeemed': '100,000',
            'received_time': time.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        self.write(f"MOCK: Confirmation email verified for PNR {pnr}")
        self.write(f"MOCK: Email contains e-ticket attachment and miles summary")
        
        return mock_email

    def verify_email_content(self, email_body, pnr=None):
        """
        Step 12: Verify email contains required information
        Expected: Booking confirmation, e-ticket attached, clear summary of miles redeemed
        
        :param email_body: Email body text
        :param pnr: PNR to verify (optional)
        :return: Dictionary with verification results
        """
        verification = {}
        
        # Check for PNR
        if pnr:
            verification['pnr_found'] = pnr in email_body
        
        # Check for booking confirmation keywords
        confirmation_keywords = ['booking confirmed', 'confirmation', 'confirmed']
        verification['confirmation_found'] = any(keyword in email_body.lower() 
                                                 for keyword in confirmation_keywords)
        
        # Check for miles redeemed information
        miles_keywords = ['miles redeemed', 'krisflyer miles', 'miles used']
        verification['miles_info_found'] = any(keyword in email_body.lower() 
                                               for keyword in miles_keywords)
        
        # Check for e-ticket mention
        eticket_keywords = ['e-ticket', 'ticket', 'attached']
        verification['eticket_mentioned'] = any(keyword in email_body.lower() 
                                                for keyword in eticket_keywords)
        
        # Check for flight details
        verification['flight_details_found'] = ('SIN' in email_body or 'Singapore' in email_body) and \
                                               ('LHR' in email_body or 'London' in email_body)
        
        # Overall verification
        verification['all_verified'] = all([
            verification.get('confirmation_found'),
            verification.get('miles_info_found'),
            verification.get('eticket_mentioned')
        ])
        
        if verification['all_verified']:
            self.write("Email contains all required information: " \
                      "confirmation, e-ticket, and miles summary")
        else:
            self.write("Warning: Email is missing some required information", level='warning')
        
        return verification

    def extract_miles_from_email(self, email_body):
        """
        Extract miles redeemed from email body
        :param email_body: Email body text
        :return: Miles amount or None
        """
        # Pattern to match miles (e.g., "100,000 KrisFlyer miles" or "100000 miles")
        miles_pattern = r'(\d{1,3}(?:,\d{3})*|\d+)\s*(?:KrisFlyer\s*)?miles'
        matches = re.findall(miles_pattern, email_body, re.IGNORECASE)
        
        if matches:
            miles = matches[0].replace(',', '')
            self.write(f"Extracted miles from email: {miles}")
            return miles
        return None

    def extract_pnr_from_email(self, email_body):
        """
        Extract PNR from email body using pattern matching
        :param email_body: Email body text
        :return: Extracted PNR or None
        """
        # Singapore Airlines PNR pattern (6 alphanumeric characters)
        pnr_pattern = r'(?:PNR|Booking Reference|Confirmation)[:\s]+([A-Z0-9]{6})\b'
        match = re.search(pnr_pattern, email_body, re.IGNORECASE)
        
        if match:
            pnr = match.group(1)
            self.write(f"Extracted PNR from email: {pnr}")
            return pnr
        return None

    def _check_mailinator(self, email_address, pnr, max_wait):
        """
        Check Mailinator inbox for Singapore Airlines confirmation email
        :param email_address: Email address to check
        :param pnr: Expected PNR
        :param max_wait: Maximum wait time
        """
        mailbox = email_address.split('@')[0]
        self.inbox_url = f"https://www.mailinator.com/v4/public/inboxes.jsp?to={mailbox}"
        self.driver.get(self.inbox_url)
        self.wait(3)
        
        start_time = time.time()
        while time.time() - start_time < max_wait:
            # Look for Singapore Airlines confirmation email
            email_row = self.get_element(
                locator=f"//td[contains(text(),'Singapore Airlines') or contains(text(),'Confirmation') or contains(text(),'{pnr}')]"
            )
            
            if email_row:
                self.click_element(email_row)
                self.wait(2)
                
                subject_element = self.get_element(locator="//div[@class='subject']")
                body_element = self.get_element(locator="//div[@id='msg_body']")
                
                email_data = {
                    'found': True,
                    'pnr': pnr,
                    'subject': self.get_text(subject_element) if subject_element else None,
                    'body': self.get_text(body_element) if body_element else None,
                    'received_time': time.strftime('%Y-%m-%d %H:%M:%S')
                }
                
                # Verify email content
                if email_data['body']:
                    verification = self.verify_email_content(email_data['body'], pnr)
                    email_data.update(verification)
                
                return email_data
            
            self.driver.refresh()
            self.wait(5)
        
        return {'found': False, 'pnr': pnr}

    def _check_mailtrap(self, email_address, pnr, max_wait):
        """
        Check Mailtrap inbox for confirmation email
        Note: This requires Mailtrap API credentials
        """
        try:
            import requests
            from config import TestConfig
            
            mailtrap_config = TestConfig.get_email_config(EMAIL_SERVICE_MAILTRAP)
            
            if not mailtrap_config.get('enabled'):
                self.write("Mailtrap service is not enabled in configuration")
                return {'found': False, 'pnr': pnr, 'error': 'Service not enabled'}
            
            api_key = mailtrap_config.get('api_key')
            inbox_id = mailtrap_config.get('inbox_id')
            
            if not api_key or not inbox_id:
                self.write("Mailtrap API key or inbox ID not configured")
                return {'found': False, 'pnr': pnr, 'error': 'Missing credentials'}
            
            # Mailtrap API endpoint
            url = f"https://mailtrap.io/api/v1/inboxes/{inbox_id}/messages"
            headers = {"Api-Token": api_key}
            
            start_time = time.time()
            while time.time() - start_time < max_wait:
                response = requests.get(url, headers=headers)
                
                if response.status_code == 200:
                    messages = response.json()
                    
                    for message in messages:
                        subject = message.get('subject', '')
                        if 'Singapore Airlines' in subject and (not pnr or pnr in subject):
                            return {
                                'found': True,
                                'pnr': pnr,
                                'subject': subject,
                                'message_id': message.get('id'),
                                'received_time': message.get('created_at')
                            }
                
                time.sleep(WAIT_MEDIUM)
            
            return {'found': False, 'pnr': pnr, 'error': 'Email not found within timeout'}
            
        except ImportError:
            self.write("requests library not available for Mailtrap integration")
            return {'found': False, 'pnr': pnr, 'error': 'Missing dependency'}
        except Exception as e:
            self.write(f"Mailtrap API error: {str(e)}")
            return {'found': False, 'pnr': pnr, 'error': str(e)}

    def wait_for_confirmation_email(self, email_address, pnr, timeout=60):
        """
        Step 12: Wait for and verify confirmation email receipt
        :param email_address: KrisFlyer email address
        :param pnr: Booking PNR
        :param timeout: Maximum wait time in seconds
        :return: True if email found and verified, False otherwise
        """
        self.write(f"Waiting for confirmation email (timeout: {timeout}s)")
        
        result = self.check_email_for_confirmation(email_address, pnr, timeout)
        
        if result and result.get('found'):
            self.write("Step 12 PASSED: Confirmation email received successfully")
            return True
        else:
            self.write("Step 12 FAILED: Confirmation email not received", level='error')
            return False
