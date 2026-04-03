"""
Reset a user's password non-interactively.
Usage:
  python reset_password.py --email user@example.com --password NewP@ssw0rd
  python reset_password.py --email user@example.com --generate   # generates a random secure password

This script requires running from the project root (where `manage.py` lives).
"""
import os
import django
import argparse
import secrets
import string

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'idvault.settings')
django.setup()

from django.contrib.auth import get_user_model

def gen_password(length=14):
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

parser = argparse.ArgumentParser(description='Reset a database user password')
parser.add_argument('--email', required=True, help='Email of the user to reset')
parser.add_argument('--password', help='New password to set (if omitted and --generate not used, will prompt)')
parser.add_argument('--generate', action='store_true', help='Generate a secure random password')
args = parser.parse_args()

User = get_user_model()
try:
    user = User.objects.get(email=args.email)
except User.DoesNotExist:
    print(f"❌ User with email {args.email} not found.")
    raise SystemExit(1)

if args.generate:
    new_pass = gen_password()
elif args.password:
    new_pass = args.password
else:
    # prompt securely
    try:
        import getpass
        new_pass = getpass.getpass('Enter new password: ')
    except Exception:
        print('Unable to securely prompt; please provide --password or --generate')
        raise SystemExit(1)

user.set_password(new_pass)
user.save()
print(f"✅ Password for {args.email} has been reset.")
# show generated password to caller only if we generated it
if args.generate:
    print(f"Generated password: {new_pass}")
else:
    print("(Password was set to the provided value)")
