"""
Deploy Notary contract to Ganache
Run this script to deploy the contract and get the correct address
"""
from web3 import Web3
import json
import time

# Connect to Ganache
web3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

# Check connection
if not web3.is_connected():
    print("❌ Cannot connect to Ganache. Make sure Ganache is running on http://127.0.0.1:7545")
    exit(1)

print("✅ Connected to Ganache")

# Get the first account (deployer)
accounts = web3.eth.accounts
deployer = accounts[0]
print(f"📋 Deployer account: {deployer}")
print(f"💰 Account balance: {web3.eth.get_balance(deployer)} Wei")

# Load contract ABI and bytecode from idvault.json
with open('idvault.json', 'r') as f:
    contract_data = json.load(f)
    contract_abi = contract_data['abi']
    contract_bytecode = contract_data.get('bytecode', contract_data.get('bin', ''))

if not contract_bytecode:
    print("❌ Error: Could not find bytecode in idvault.json")
    print("   Make sure idvault.json contains the 'bytecode' or 'bin' field")
    exit(1)

print("📝 Creating contract factory...")

# Create contract factory
NotaryContract = web3.eth.contract(abi=contract_abi, bytecode=contract_bytecode)

# Estimate gas
print("⛽ Estimating gas...")
try:
    constructor_tx = NotaryContract.constructor()
    estimated_gas = constructor_tx.estimate_gas({'from': deployer})
    print(f"   Estimated gas: {estimated_gas}")
except Exception as e:
    print(f"⚠️  Could not estimate gas, using default: {e}")
    estimated_gas = 3000000

# Deploy the contract
print("🚀 Deploying contract...")
try:
    tx_hash = NotaryContract.constructor().transact({
        'from': deployer,
        'gas': estimated_gas,
        'gasPrice': web3.eth.gas_price
    })
    
    print(f"   Transaction hash: {tx_hash.hex()}")
    print("   Waiting for receipt...")
    
    # Wait for transaction receipt
    receipt = web3.eth.wait_for_transaction_receipt(tx_hash, timeout=30)
    
    contract_address = receipt['contractAddress']
    print(f"\n✅ Contract deployed successfully!")
    print(f"📍 Contract address: {contract_address}")
    print(f"   Gas used: {receipt['gasUsed']}")
    
    # Verify contract
    print("\n🔍 Verifying contract...")
    deployed_contract = web3.eth.contract(address=contract_address, abi=contract_abi)
    
    # Call a view function to verify deployment
    try:
        user_count = deployed_contract.functions.getUserCount().call()
        notary_count = deployed_contract.functions.getNotaryCount().call()
        print(f"   User count: {user_count}")
        print(f"   Notary count: {notary_count}")
        print("✅ Contract is working correctly!")
    except Exception as e:
        print(f"⚠️  Could not verify contract functions: {e}")
    
    # Save the address to a config file
    config = {
        'contract_address': contract_address,
        'deployer': deployer,
        'deployed_at': time.strftime("%Y-%m-%d %H:%M:%S"),
        'network': 'Ganache'
    }
    
    with open('contract_config.json', 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"\n📁 Configuration saved to contract_config.json")
    print("\n🔧 UPDATE YOUR CODE:")
    print(f"   Replace the contract address in NotaryApp/views.py with:")
    print(f"   deployed_contract_address = '{contract_address}'")
    
except Exception as e:
    print(f"❌ Deployment failed: {e}")
    import traceback
    traceback.print_exc()
    exit(1)
