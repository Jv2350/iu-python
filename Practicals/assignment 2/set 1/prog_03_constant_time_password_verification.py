# Constant-time password verification

import secrets
import getpass


def verify_password(user_input, stored_password):
    """Compare two passwords using constant-time comparison."""

    return secrets.compare_digest(
        user_input.encode("utf-8"), stored_password.encode("utf-8")
    )


# Stored API key (demonstration only)
stored_api_key = "CyberSecurity@2026"


# Accept API key from user
user_api_key = getpass.getpass("Enter your API key: ")


# Verify API key
if verify_password(user_api_key, stored_api_key):

    print("Authentication Successful!")
    print("Access Granted.")

else:

    print("Authentication Failed!")
    print("Access Denied.")
