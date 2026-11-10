# Role-based access control system

username = input("Enter username: ").strip()
role = input("Enter role (admin/user/guest): ").lower().strip()

authenticated = input("Is the user authenticated? (yes/no): ").lower().strip()

if not username:
    print("Access Denied: Invalid username.")

elif authenticated != "yes":
    print("Access Denied: Authentication failed.")

elif role == "admin":
    print("Access Granted: Full administrative access.")

elif role == "user":
    print("Access Granted: Limited user access.")

elif role == "guest":
    print("Access Restricted: Read-only access.")

else:
    print("Access Denied: Unauthorized role.")
