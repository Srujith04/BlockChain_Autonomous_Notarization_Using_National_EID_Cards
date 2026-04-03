"""
Verify user password in database
Usage: python verify_password.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'idvault.settings')
django.setup()

from NotaryApp.models import CustomUser

print("\n" + "=" * 80)
print("DATABASE PASSWORD VERIFICATION")
print("=" * 80 + "\n")

# Get email from user
email = input("Enter user email: ").strip()
password = input("Enter password to verify: ").strip()

try:
    user = CustomUser.objects.get(email=email)
    
    # Check password
    if user.check_password(password):
        print(f"\n✅ Password is CORRECT for {email}")
    else:
        print(f"\n❌ Password is INCORRECT for {email}")
        
except CustomUser.DoesNotExist:
    print(f"\n❌ User {email} not found in database")

print("\n" + "=" * 80 + "\n")
