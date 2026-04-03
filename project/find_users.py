#!/usr/bin/env python
import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Notary.settings')
django.setup()

from NotaryApp.models import CustomUser

print("\n" + "=" * 80)
print("ALL REGISTERED USERS IN DATABASE")
print("=" * 80 + "\n")

users = CustomUser.objects.all()
total = users.count()

print(f"Total Users: {total}\n")

if total > 0:
    print(f"{'#':<5} {'Email':<50} {'Active':<10}")
    print("-" * 80)
    for i, user in enumerate(users, 1):
        print(f"{i:<5} {user.email:<50} {str(user.is_active):<10}")
else:
    print("No users found in database.")

print("\n" + "=" * 80)
