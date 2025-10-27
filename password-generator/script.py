import string
import secrets
import pyperclip

print("=== Secure Password Generator ===\n")

length = int(input("Password length (8-32): "))

if length < 8 or length > 32:
    print("⚠️  Length must be between 8 and 32!")
else:
    print("\nInclude:")
    use_digits = input("Numbers? (y/n): ").lower() == 'y'
    use_special = input("Special characters? (y/n): ").lower() == 'y'
    
    # Build character set
    chars = ""
    chars += string.ascii_uppercase
    chars += string.ascii_lowercase
    if use_digits:
        chars += string.digits
    if use_special:
        chars += "!@#$%^&*"
    
    if not chars:
        print("\n⚠️  You must select at least one character type!")
    else:
        # Generate secure password
        password = ''.join(secrets.choice(chars) for _ in range(length))
        
        print(f"\n{'='*50}")
        print(f"Generated Password: {password}")
        print(f"{'='*50}")
        
        # Copy to clipboard
        pyperclip.copy(password)
        print("\n✓ Password copied to clipboard!")