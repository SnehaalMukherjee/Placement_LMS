from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

password_to_hash = "admin123"

hashed_password = pwd_context.hash(password_to_hash)

print("--- New Password Hash ---")
print("Yeh raha aapka naya hash. Isse copy kar lein:")
print(hashed_password)