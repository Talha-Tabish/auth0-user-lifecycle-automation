"""
Auth0 User Lifecycle Automation
Purpose: Automate user provisioning, updates, and offboarding via Auth0 API
Author: Muhammad Tabish
Date: October 2025
"""

import requests
import json
import logging
from datetime import datetime
from typing import Dict, Optional

# Import credentials from config file
from config import AUTH0_DOMAIN, AUTH0_CLIENT_ID, AUTH0_CLIENT_SECRET, AUTH0_AUDIENCE

# Configure logging for audit trail
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('auth0_operations.log'),
        logging.StreamHandler()
    ]
)

class Auth0UserManager:
    """Manages user operations in Auth0"""
    
    def __init__(self):
        self.domain = AUTH0_DOMAIN
        self.client_id = AUTH0_CLIENT_ID
        self.client_secret = AUTH0_CLIENT_SECRET
        self.audience = AUTH0_AUDIENCE
        self.base_url = f"https://{self.domain}/api/v2"
        self.access_token = None
        
        # Get access token on initialization
        self._get_access_token()
    
    def _get_access_token(self):
        """Get OAuth2 access token from Auth0"""
        logging.info("Requesting access token from Auth0...")
        
        url = f"https://{self.domain}/oauth/token"
        
        payload = {
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "audience": self.audience,
            "grant_type": "client_credentials"
        }
        
        headers = {"content-type": "application/json"}
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            
            token_data = response.json()
            self.access_token = token_data["access_token"]
            logging.info("Access token obtained successfully")
            
        except Exception as e:
            logging.error(f"Failed to get access token: {str(e)}")
            raise
    
    def create_user(self, email: str, password: str, first_name: str, last_name: str) -> Optional[Dict]:
        """
        Create a new user in Auth0
        
        Args:
            email: User's email address
            password: Temporary password for user
            first_name: User's first name
            last_name: User's last name
        
        Returns:
            User object if successful, None if failed
        """
        logging.info(f"Attempting to create user: {email}")
        
        url = f"{self.base_url}/users"
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        user_data = {
            "email": email,
            "password": password,
            "connection": "Username-Password-Authentication",
            "email_verified": False,
            "given_name": first_name,
            "family_name": last_name,
            "name": f"{first_name} {last_name}"
        }
        
        try:
            response = requests.post(url, headers=headers, json=user_data, timeout=30)
            response.raise_for_status()
            
            user = response.json()
            logging.info(f"SUCCESS: User created with ID: {user['user_id']}")
            return user
            
        except requests.exceptions.HTTPError as e:
            logging.error(f"HTTP Error: {e.response.status_code} - {e.response.text}")
            return None
        except Exception as e:
            logging.error(f"Request failed: {str(e)}")
            return None
    
    def get_user(self, user_id: str) -> Optional[Dict]:
        """Get user details by ID"""
        logging.info(f"Fetching user: {user_id}")
        
        url = f"{self.base_url}/users/{user_id}"
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        try:
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()
            
            user = response.json()
            logging.info(f"SUCCESS: Retrieved user {user['email']}")
            return user
            
        except requests.exceptions.HTTPError as e:
            logging.error(f"HTTP Error: {e.response.status_code} - {e.response.text}")
            return None
        except Exception as e:
            logging.error(f"Request failed: {str(e)}")
            return None
    
    def update_user(self, user_id: str, updates: Dict) -> Optional[Dict]:
        """
        Update user profile
        
        Args:
            user_id: Auth0 user ID
            updates: Dictionary of fields to update
        """
        logging.info(f"Updating user: {user_id}")
        
        url = f"{self.base_url}/users/{user_id}"
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.patch(url, headers=headers, json=updates, timeout=30)
            response.raise_for_status()
            
            user = response.json()
            logging.info(f"SUCCESS: Updated user {user_id}")
            return user
            
        except requests.exceptions.HTTPError as e:
            logging.error(f"HTTP Error: {e.response.status_code} - {e.response.text}")
            return None
        except Exception as e:
            logging.error(f"Request failed: {str(e)}")
            return None
    
    def delete_user(self, user_id: str) -> bool:
        """Delete user from Auth0"""
        logging.info(f"Deleting user: {user_id}")
        
        url = f"{self.base_url}/users/{user_id}"
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        try:
            response = requests.delete(url, headers=headers, timeout=30)
            response.raise_for_status()
            
            logging.info(f"SUCCESS: Deleted user {user_id}")
            return True
            
        except requests.exceptions.HTTPError as e:
            logging.error(f"HTTP Error: {e.response.status_code} - {e.response.text}")
            return False
        except Exception as e:
            logging.error(f"Request failed: {str(e)}")
            return False
    
    def list_users(self, max_results: int = 10) -> list:
        """List all users in tenant"""
        logging.info(f"Fetching up to {max_results} users")
        
        url = f"{self.base_url}/users?per_page={max_results}"
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        try:
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()
            
            users = response.json()
            logging.info(f"SUCCESS: Retrieved {len(users)} users")
            return users
            
        except Exception as e:
            logging.error(f"Request failed: {str(e)}")
            return []


# Comprehensive testing
if __name__ == "__main__":
    print("\n" + "="*60)
    print("AUTH0 USER LIFECYCLE AUTOMATION - FULL TEST")
    print("="*60 + "\n")
    
    # Initialize manager
    manager = Auth0UserManager()
    
    # Test 1: Create User
    print("\n--- TEST 1: CREATE USER ---")
    new_user = manager.create_user(
        email="demo.user@example.com",
        password="SecurePass123!",
        first_name="Demo",
        last_name="User"
    )
    
    if new_user:
        user_id = new_user['user_id']
        print(f"User created: {user_id}")
    else:
        print("Creation failed")
        exit(1)
    
    # Test 2: Get User
    print("\n--- TEST 2: GET USER DETAILS ---")
    retrieved_user = manager.get_user(user_id)
    if retrieved_user:
        print(f"Retrieved: {retrieved_user['email']}")
        print(f"Name: {retrieved_user['name']}")
    else:
        print("Retrieval failed")
    
    # Test 3: Update User
    print("\n--- TEST 3: UPDATE USER ---")
    updated_user = manager.update_user(user_id, {
        "given_name": "Updated",
        "family_name": "Name",
        "user_metadata": {"department": "Engineering"}
    })
    if updated_user:
        print(f"Updated: {updated_user['name']}")
    else:
        print("Update failed")
    
    # Test 4: List Users
    print("\n--- TEST 4: LIST ALL USERS ---")
    all_users = manager.list_users(max_results=5)
    print(f"Found {len(all_users)} users:")
    for user in all_users:
        print(f"  - {user['email']} ({user['user_id']})")
    
    # Test 5: Delete User
    print("\n--- TEST 5: DELETE USER ---")
    deleted = manager.delete_user(user_id)
    if deleted:
        print(f"Deleted user: {user_id}")
    else:
        print("Deletion failed")
    
    print("\n" + "="*60)
    print("ALL TESTS COMPLETE")
    print("="*60 + "\n")