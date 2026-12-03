print("=== Login Attempt Limiter System ===")

# Stored credentials (simulation)
correct_username = "admin"
correct_password = "admin123"

max_attempts = 3
attempts = 0

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("✅ Login Successful – Access Granted")
        break
    else:
        attempts += 1
        remaining = max_attempts - attempts
        print(f"❌ Invalid credentials. Attempts left: {remaining}")

if attempts == max_attempts:
    print("🚫 Account Locked due to multiple failed login attempts")
