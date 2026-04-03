"""
View all registered users and their credentials from blockchain
Run: python view_users.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'idvault.settings')
django.setup()

from NotaryApp.models import CustomUser
from NotaryApp.views import usersList, contract

# Get blockchain users
print("=" * 80)
print("BLOCKCHAIN REGISTERED USERS")
print("=" * 80)

if usersList:
    print(f"\n{'#':<3} {'Email':<35} {'Password':<20}")
    print("-" * 80)
    for i, user in enumerate(usersList, 1):
        email, password, confirm_password = user
        print(f"{i:<3} {email:<35} {password:<20}")
else:
    print("No users found in blockchain.")

# Get Django database users
print("\n" + "=" * 80)
print("DATABASE REGISTERED USERS")
print("=" * 80)

users = CustomUser.objects.all().values('email', 'is_active', 'date_joined')
if users.exists():
    print(f"\n{'#':<3} {'Email':<40} {'Active':<10} {'Joined':<20}")
    print("-" * 80)
    for i, user in enumerate(users, 1):
        print(f"{i:<3} {user['email']:<40} {str(user['is_active']):<10} {str(user['date_joined']):<20}")
else:
    print("No users found in database.")

print("\n" + "=" * 80)
