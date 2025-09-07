from passlib.context import CryptContext

# This context should be the same as in your auth.py
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# --- Test Case 1: Password Verification ---
def test_password_verification(plain_password: str, hashed_password: str):
    """
    Checks if a plain password matches a given hash.
    """
    print("--- Running Password Verification Test ---")
    print(f"Plain Password to check: '{plain_password}'")
    print(f"Stored Hash to check against: '{hashed_password}'")
    
    try:
        is_verified = pwd_context.verify(plain_password, hashed_password)
        if is_verified:
            print("\n>>> RESULT: SUCCESS! The password and hash match.")
        else:
            print("\n>>> RESULT: FAILURE! The password and hash DO NOT match.")
    except Exception as e:
        print(f"\n>>> ERROR: An exception occurred during verification: {e}")
    print("-" * 40)


# --- Test Case 2: Generate a New Password Hash ---
def generate_new_password_hash(password_to_hash: str):
    """
    Generates a new bcrypt hash for a given password.
    """
    print("\n--- Running New Hash Generation ---")
    print(f"Generating hash for password: '{password_to_hash}'")
    
    new_hash = pwd_context.hash(password_to_hash)
    
    print("\n>>> RESULT: New Hash Generated!")
    print("Copy the hash below and save it in your database:")
    print(new_hash)
    print("-" * 40)


# --- How to Run the Tests ---
if __name__ == "__main__":
    # To run a test, uncomment the function call you want to use.
    
    # Example 1: Test the password for 'amit.sharma@example.com'
    # amit_hash = "$2b$12$SWA.UfP50DSK1uSbEVdJJu/A9c4aW1b/dYk6F.V0e5I.D2jC4c8a."
    # test_password_verification(plain_password="password123", hashed_password=amit_hash)
    
    # Example 2: Generate a hash for a new user with password 'new_student_pass'
    generate_new_password_hash(password_to_hash="new_student_pass")