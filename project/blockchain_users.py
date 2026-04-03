"""
Retrieve all user credentials from blockchain
Run: python blockchain_users.py
"""
from web3 import Web3
import json

# Connect to Ganache
web3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

# Check connection
if not web3.is_connected():
    print("❌ Cannot connect to Ganache on http://127.0.0.1:7545")
    exit(1)

print("✅ Connected to Ganache\n")

# Load contract ABI
with open('idvault.json', 'r') as f:
    contract_data = json.load(f)
    contract_abi = contract_data['abi']

# Contract address (deployed address)
contract_address = '0x269C3D093E016A5E9a2ea81Bd05a1BA68f0f7570'

# Create contract instance
contract = web3.eth.contract(address=contract_address, abi=contract_abi)

print("=" * 100)
print("BLOCKCHAIN REGISTERED USERS (SMART CONTRACT)")
print("=" * 100 + "\n")

try:
    # Get user count
    user_count = contract.functions.getUserCount().call()
    print(f"Total Users on Blockchain: {user_count}\n")
    
    if user_count > 0:
        print(f"{'#':<5} {'Email':<40} {'Password':<30}")
        print("-" * 100)
        
        for i in range(user_count):
            email = contract.functions.getEmail(i).call()
            password = contract.functions.getPassword(i).call()
            confirm_password = contract.functions.getConfirm_password(i).call()
            
            print(f"{i+1:<5} {email:<40} {password:<30}")
    else:
        print("No users found on blockchain.")
        
except Exception as e:
    print(f"❌ Error retrieving users: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 100)
