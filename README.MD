# Auth0 User Lifecycle Automation

![Auth0 Users](screenshots/SC_1_Users.png)

Enterprise-grade identity management automation demonstrating core IAM engineering skills.

## Project Overview

This project automates the complete user lifecycle in Auth0 using Python and REST APIs, demonstrating practical IAM engineering capabilities including user provisioning, profile management, and secure offboarding.

**Built by:** Muhammad Tabish  
**Date:** October 2025  
**Tech Stack:** Python 3.13, Auth0 Management API, OAuth2

## Features

- **User Provisioning:** Automated account creation with validation
- **Profile Management:** Dynamic attribute updates  
- **User Retrieval:** Query user details by ID
- **User Deletion:** Secure account removal for offboarding
- **Bulk Operations:** List and manage multiple users
- **Audit Logging:** Complete activity tracking for compliance
- **Error Handling:** Production-grade exception management
- **OAuth2 Authentication:** Secure API access using client credentials flow

## Technical Skills Demonstrated

- REST API integration and consumption
- OAuth2 client credentials flow implementation
- Python object-oriented programming
- Error handling and logging best practices
- Secure credential management
- IAM lifecycle automation (joiner/mover/leaver processes)

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Auth0 account (free at auth0.com)

### Installation

1. Clone the repository
2. Install dependencies: `pip install requests`
3. Create config.py with your Auth0 credentials
4. Run: `python okta_user_manager.py`

### Getting Auth0 Credentials

1. Sign up at https://auth0.com
2. Navigate to Applications → Create Application
3. Select "Machine to Machine Application"
4. Authorize the "Auth0 Management API"
5. Grant permissions: read:users, create:users, update:users, delete:users
6. Copy Domain, Client ID, and Client Secret to config.py

### Config.py Example
```python
AUTH0_DOMAIN = "your-tenant.us.auth0.com"
AUTH0_CLIENT_ID = "your_client_id"
AUTH0_CLIENT_SECRET = "your_client_secret"
AUTH0_AUDIENCE = "https://your-tenant.us.auth0.com/api/v2/"

### Usage Examples: 

1. **Create a user**: 

manager = Auth0UserManager()
new_user = manager.create_user(
    email="john.doe@company.com",
    password="TempPass123!",
    first_name="John",
    last_name="Doe"
)

2. **Update User Profile**: 
manager.update_user(user_id, {
    "given_name": "Jonathan",
    "user_metadata": {"department": "Engineering"}
})

3. **List All Users**: 

users = manager.list_users(max_results=50)


## Security Considerations

- **NEVER commit config.py to GitHub**
- Store secrets in environment variables for production
- Rotate client secrets every 90 days
- Use least-privilege access (only grant required permissions)

## Real-World Applications

- **Employee Onboarding:** Auto-provision accounts when HR adds new employees
- **Role Changes:** Update access when employees change departments
- **Offboarding:** Immediately revoke access when employees leave
- **Compliance Audits:** Generate user access reports for SOX, HIPAA, PCI-DSS

## Logging

All operations are logged to `auth0_operations.log` with timestamps and status for compliance and troubleshooting.

## Testing

Run: `python okta_user_manager.py`

Tests cover: User creation, retrieval, updates, listing, and deletion.

## Contact

**Muhammad Tabish**  
GitHub: [@Talha-Tabish](https://github.com/Talha-Tabish)  
Email: muhammad.tabish@ontariotechu.net

---

*Note: This is a learning project demonstrating IAM automation concepts. For production use, implement additional security controls, monitoring, and compliance measures appropriate to your organization's requirements.*
