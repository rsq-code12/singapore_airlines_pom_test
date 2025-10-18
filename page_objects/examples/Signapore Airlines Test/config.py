"""
Configuration file for Singapore Airlines Test automation
Contains test settings and environment configurations
"""

import os
from typing import Dict, Any

# Test environment settings
class TestConfig:
    """Test configuration class"""
    
    # Browser settings
    DEFAULT_BROWSER = "chrome"
    HEADLESS_MODE = False
    IMPLICIT_WAIT = 10
    PAGE_LOAD_TIMEOUT = 30
    
    # Test data settings
    TEST_DATA_PATH = os.path.join(os.path.dirname(__file__), "test_data")
    
    # Email testing configuration
    EMAIL_CONFIG = {
        "default_service": "mock",
        "mock": {
            "enabled": True,
            "delay_seconds": 2
        },
        "mailinator": {
            "enabled": False,
            "api_key": os.getenv("MAILINATOR_API_KEY", ""),
            "domain": "mailinator.com"
        },
        "mailtrap": {
            "enabled": False,
            "api_key": os.getenv("MAILTRAP_API_KEY", ""),
            "inbox_id": os.getenv("MAILTRAP_INBOX_ID", "")
        }
    }
    
    # Test user credentials
    TEST_USERS = {
        "krisflyer_member": {
            "username": os.getenv("KRISFLYER_USERNAME", "test_user"),
            "password": os.getenv("KRISFLYER_PASSWORD", "test_password"),
            "first_name": "John",
            "last_name": "Doe",
            "email": "john.doe@example.com",
            "phone": "+65 9123 4567",
            "krisflyer_number": "123456789"
        }
    }
    
    # Flight search defaults
    FLIGHT_SEARCH_DEFAULTS = {
        "origin": "SIN",
        "destination": "LHR",
        "cabin_class": "Economy",
        "adults": 1,
        "children": 0,
        "infants": 0
    }
    
    # Retry settings
    RETRY_CONFIG = {
        "max_attempts": 3,
        "retry_delay": 1,
        "timeout_seconds": 30
    }
    
    # Screenshot settings
    SCREENSHOT_CONFIG = {
        "enabled": True,
        "on_failure": True,
        "directory": os.path.join(os.path.dirname(__file__), "screenshots")
    }
    
    # Logging configuration
    LOGGING_CONFIG = {
        "level": "INFO",
        "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        "file_path": os.path.join(os.path.dirname(__file__), "logs", "test.log")
    }

    @classmethod
    def get_email_config(cls, service: str = None) -> Dict[str, Any]:
        """Get email configuration for specified service"""
        service = service or cls.EMAIL_CONFIG["default_service"]
        return cls.EMAIL_CONFIG.get(service, cls.EMAIL_CONFIG["mock"])
    
    @classmethod
    def get_test_user(cls, user_type: str = "krisflyer_member") -> Dict[str, str]:
        """Get test user credentials"""
        return cls.TEST_USERS.get(user_type, cls.TEST_USERS["krisflyer_member"])
    
    @classmethod
    def is_headless(cls) -> bool:
        """Check if tests should run in headless mode"""
        return os.getenv("HEADLESS", str(cls.HEADLESS_MODE)).lower() == "true"
    
    @classmethod
    def get_browser(cls) -> str:
        """Get browser type for testing"""
        return os.getenv("BROWSER", cls.DEFAULT_BROWSER).lower()