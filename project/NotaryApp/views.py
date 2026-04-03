import os
import json
import requests
import hashlib
from datetime import date
from django.contrib import messages
from web3 import Web3, HTTPProvider
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.http import HttpResponseBadRequest
# from social_core.exceptions import AuthException  # Temporarily disabled
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth.hashers import make_password
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt, csrf_protect
from django.contrib.auth import authenticate, login, get_user_model
from .forms import SignUpForm, UserProfileForm, UserDetailUpdateForm
from .models import UserProfile, Document, VerificationRequest, CustomUser
global contract, web3, usersList, notaryList

web3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

# Check connection
if web3.is_connected():
    print("✅ Connected to Ganache from Django")
else:
    print("❌ Ganache connection failed")


@csrf_exempt
def chat_proxy(request):
	if request.method != "POST":
		return HttpResponseBadRequest("POST required")
	try:
		payload = json.loads(request.body.decode("utf-8"))
	except Exception:
		return HttpResponseBadRequest("Invalid JSON")
	try:
		resp = requests.post("http://127.0.0.1:5001/chat", json=payload, timeout=10)
		return JsonResponse(resp.json(), status=resp.status_code)
	except requests.exceptions.RequestException:
		return JsonResponse({"error": "Chatbot service unavailable"}, status=503)

# Your contract details (replace with your own)
contract_address = web3.to_checksum_address("0xABB0fE3Ceb8d5C0558e084Bb3b624AfdF92783b0")

# Paste your ABI JSON (from Remix) inside the triple quotes
contract_abi = json.loads('''[
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": true,
				"internalType": "uint256",
				"name": "_nId",
				"type": "uint256"
			}
		],
		"name": "notaryCreated",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": true,
				"internalType": "uint256",
				"name": "_userId",
				"type": "uint256"
			}
		],
		"name": "userCreated",
		"type": "event"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "uname",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "fname",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "ha",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "sig",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "dd",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "k",
				"type": "string"
			}
		],
		"name": "RegisterHash",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "deleteKey",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getAddress",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getDate",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getEmail",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getFilename",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getHashcode",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getKey",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [],
		"name": "getNotaryCount",
		"outputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getOwner",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getPassword",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getPhone",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getSignature",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [],
		"name": "getUserCount",
		"outputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "i",
				"type": "uint256"
			}
		],
		"name": "getUsername",
		"outputs": [
			{
				"internalType": "string",
				"name": "",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [],
		"name": "notaryCount",
		"outputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"name": "notaryList",
		"outputs": [
			{
				"internalType": "string",
				"name": "username",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "filename",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "hash",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "signature",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "date",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "key",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "uname",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "pass",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "phone",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "emailid",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "homes_address",
				"type": "string"
			}
		],
		"name": "saveUser",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [],
		"name": "userCount",
		"outputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint256",
				"name": "",
				"type": "uint256"
			}
		],
		"name": "userList",
		"outputs": [
			{
				"internalType": "string",
				"name": "username",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "password",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "phone",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "email",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "home_address",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	}
]
''')

# Create a contract instance
contract = web3.eth.contract(address=contract_address, abi=contract_abi)

# Set default account for transactions
web3.eth.defaultAccount = web3.eth.accounts[0]

def getContract():
    global contract, web3
    blockchain_address = 'http://127.0.0.1:7545'
    web3 = Web3(HTTPProvider(blockchain_address))
    web3.eth.defaultAccount = web3.eth.accounts[0]
    with open('idvault.json') as file:
        contract_json = json.load(file)
        contract_abi = contract_json['abi']
    deployed_contract_address = '0xeB370d7FD5C4242d721EC8B3B56798fd95fe8e90'
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)

def getUsersList():
    global usersList
    usersList = []
    count = contract.functions.getUserCount().call()
    for i in range(count):
        email = contract.functions.getEmail(i).call()
        password = contract.functions.getPassword(i).call()
        confirm_password = contract.functions.getConfirm_password(i).call()
        usersList.append([email, password, confirm_password])

def getNotary():
    global notaryList
    notaryList = []
    count = contract.functions.getNotaryCount().call()
    for i in range(count):
        uname = contract.functions.getOwner(i).call()
        fname = contract.functions.getFilename(i).call()
        hashcode = contract.functions.getHashcode(i).call()
        dd = contract.functions.getDate(i).call()
        signature = contract.functions.getSignature(i).call()
        key = contract.functions.getKey(i).call()
        notaryList.append([uname, fname, hashcode, signature, dd, key])

# Initialize contract and load data on first use
try:
    getContract()
    getUsersList()
    getNotary()
except Exception as e:
    print(f"⚠️  Warning: Could not load blockchain data on startup: {e}")
    print("This is expected if Ganache is not running yet. Data will be loaded on first request.")

def index(request):
    return render(request, 'index.html')

def Login(request):
    return render(request, 'Login.html')

def Signup(request):
    return render(request, 'Signup.html')

def SignupAction(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created! Please complete your profile.")
            return redirect('complete_profile')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = SignUpForm()
    return render(request, 'Signup.html', {'form': form})

def LoginAction(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            if not hasattr(user, 'profile'):
                UserProfile.objects.create(user=user)
            return redirect('dashboard')
        else:
            if not CustomUser.objects.filter(email=email).exists():
                messages.error(request, 'No account found with this email. Please register first.')
            else:
                messages.error(request, 'Invalid credentials. Please try again.')
    return render(request, 'Login.html')


@login_required
def complete_profile(request):
    if hasattr(request.user, 'profile'):
        return redirect('dashboard')  # Already completed

    if request.method == 'POST':
        form = CompleteProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, "Profile completed successfully!")
            return redirect('dashboard')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = CompleteProfileForm()
    return render(request, 'CompleteProfile.html', {'form': form})

@login_required
def dashboard(request):
    profile = request.user.profile  
    required_fields = [
        profile.name,
        profile.phone,
        profile.address,
        profile.aadhaar,
        profile.profile_picture
    ]
    show_profile_modal = not all(required_fields)
    documents = Document.objects.filter(user=request.user)
    total = documents.count()
    verified = documents.filter(status='Verified').count()
    pending = documents.filter(status='Pending').count()
    return render(request, 'dashboard.html', {
        'documents': documents,
        'total': total,
        'verified': verified,
        'pending': pending,
        'profile': profile,
        'show_profile_modal': show_profile_modal  
    })

@login_required
def AddNotary(request):
    return render(request, 'add_notary.html')
@csrf_protect
@login_required
def AddNotaryAction(request):
    if request.method == 'POST':
        pin = request.POST.get('pin')
        uploaded_file = request.FILES.get('document')
        if not uploaded_file or not pin:
            return JsonResponse({'status': 'error', 'message': 'Please provide both a document and a PIN.'})
        filedata = uploaded_file.read()
        filename = uploaded_file.name
        hashcode = hashlib.sha256(filedata).hexdigest()
        key = hashlib.sha256(pin.encode()).hexdigest()
        if Document.objects.filter(file_hash=hashcode).exists():
            return JsonResponse({'status': 'error', 'message': 'This document is already notarized.'})
        tx_hash = contract.functions.RegisterHash(
            request.user.email,
            filename,
            hashcode,
            pin,
            str(date.today()),
            key
        ).transact({'from': web3.eth.defaultAccount})
        web3.eth.waitForTransactionReceipt(tx_hash)
        Document.objects.create(
            user=request.user,
            file=uploaded_file,            
            pin=pin,
            file_hash=hashcode,
            status='Notarized'
        )
        return JsonResponse({'status': 'success', 'message': 'Notary added successfully!'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})

@login_required
@csrf_exempt
def delete_document(request, doc_id):
    doc = get_object_or_404(Document, id=doc_id, user=request.user)
    if request.method == 'POST':
        doc.delete()
    return redirect('dashboard')

@login_required
def DeleteNotary(request):
    user = request.user.email
    output = '''
    <div class="container"><h6>Delete Notarized Documents</h6><table>
        <tr><th>Owner</th><th>File Name</th><th>Hash</th><th>Signature</th><th>Date</th><th>Key</th><th>Delete</th></tr>
    '''
    for i, nl in enumerate(notaryList):
        if nl[0] == user and nl[2] != "Delete":
            signature = nl[3].split('$')[0]
            notary_text = nl[3].split('$')[1]
            output += f'''
            <tr><td>{nl[0]}</td><td>{nl[1]}</td><td>{nl[2][:20]}</td><td>{signature}</td>
            <td>{nl[4]}</td><td>{nl[5][:20]}</td>
            <td><a href='DeleteNotaryAction?file={i}'>Click</a></td></tr>
            <tr><td colspan='7'>Notary Text: {notary_text}</td></tr>
            '''
    output += '</table></div>'
    return render(request, 'UserScreen.html', {'data': output})

def DeleteNotaryAction(request):
    rid = int(request.GET['file'])
    contract.functions.deleteKey(rid).transact()
    notaryList[rid][2] = "Delete"
    return render(request, 'UserScreen.html', {'data': "Key deleted from Blockchain"})

@login_required
def ViewNotary(request):
    user = request.user.email
    output = '''
    <div class="container"><h6>Notarized Documents</h6><table>
        <tr><th>Owner</th><th>File Name</th><th>Hash</th><th>Signature</th><th>Date</th><th>Key</th></tr>
    '''
    for nl in notaryList:
        if nl[0] == user:
            signature = nl[3].split('$')[0]
            notary_text = nl[3].split('$')[1]
            output += f'''
            <tr><td>{nl[0]}</td><td>{nl[1]}</td><td>{nl[2][:20]}</td>
            <td>{signature}</td><td>{nl[4]}</td><td>{nl[5][:20]}</td></tr>
            <tr><td colspan='6'>Notary Text: {notary_text}</td></tr>
            '''
    output += '</table></div>'
    return render(request, 'UserScreen.html', {'data': output})

def VerifierLogin(request):
    return render(request, 'VerifierLogin.html')

def VerifierLoginAction(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        pwd = request.POST.get('password')
        if email == 'verifier@gmail.com' and pwd == '123456':
            request.session['verifier_email'] = email
            return redirect('VerifyNotary')
        else:
            messages.error(request, 'Invalid email or password.')
            return redirect('VerifierLogin')

def VerifyNotary(request):
    # Refresh notary list from blockchain
    try:
        getNotary()
    except Exception as e:
        print(f"Warning: Could not refresh notary list: {e}")

    verification_requests = Document.objects.filter(is_verification_request=True, status='Pending')
    verified_docs = Document.objects.filter(is_verification_request=False).exclude(status='Pending')
    total = Document.objects.count()
    verified = Document.objects.filter(status='Verified').count()
    pending = Document.objects.filter(status='Pending').count()
    return render(request, 'VerifyNotary.html', {
        'verification_requests': verification_requests,
        'verified_docs': verified_docs,
        'total_count': total,
        'verified_count': verified,
        'pending_count': pending,
    })

@csrf_exempt
def VerifyNotaryAction(request):
    if request.method == 'POST':
        pin = request.POST.get('t1')
        filedata = request.FILES['t2'].read()
        hashcode = hashlib.sha256(filedata).hexdigest()
        key = hashlib.sha256(pin.encode()).hexdigest()

        print(f"DEBUG: Verification attempt - Hash: {hashcode[:16]}..., Key: {key[:16]}..., notaryList length: {len(notaryList)}")

        matched = False
        for i, nl in enumerate(notaryList):
            print(f"DEBUG: Checking notary {i}: hash={nl[2][:16]}..., key={nl[5][:16]}...")
            if nl[2] == hashcode and nl[5] == key:
                print(f"DEBUG: Match found for notary {i}")
                # Find matching pending request
                try:
                    doc = Document.objects.get(file_hash=hashcode, pin=pin, status='Pending', is_verification_request=True)
                    doc.status = "Verified"
                    doc.is_verification_request = False
                    doc.save()
                    matched = True
                    # Send result to user (email/notification - optional)
                    messages.success(request, "Document verified successfully.")
                    break
                except Document.DoesNotExist:
                    print(f"DEBUG: No pending document found with hash={hashcode}, pin={pin}")
                    pass

        if not matched:
            print("DEBUG: No match found in notaryList")
            # Try to find a pending doc that matches file hash but wrong PIN
            doc_qs = Document.objects.filter(file_hash=hashcode, status='Pending', is_verification_request=True)
            print(f"DEBUG: Found {doc_qs.count()} pending docs with matching hash")
            for doc in doc_qs:
                doc.status = "Rejected"
                doc.is_verification_request = False
                doc.save()
            messages.error(request, "Verification failed. Document is not notarized.")

    return redirect('VerifyNotary')

def verifier_dashboard(request):
    verification_requests = Document.objects.filter(is_verification_request=True, status='Pending')
    total = Document.objects.count()
    verified = Document.objects.filter(status='Verified').count()
    pending = Document.objects.filter(status='Pending').count()  
    return render(request, 'verifier_dashboard.html', {
        'verification_requests': verification_requests,
        'data': '',
        'total_count': total,
        'verified_count': verified,
        'pending_count': pending,
    })

@login_required
def view_notary_profile(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    return render(request, 'view_profile.html', {'profile': profile})

@login_required
def update_user_details(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    if request.method == 'POST':
        form = UserDetailUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = UserDetailUpdateForm(instance=profile)
    return render(request, 'update_user_details.html', {'form': form})
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def edit_profile(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('dashboard')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserProfileForm(instance=profile)
    
    return render(request, 'edit_profile.html', {'form': form})

@login_required
def delete_doc(request, doc_id):
    doc = get_object_or_404(Document, id=doc_id, user=request.user)
    doc.delete()
    return redirect('dashboard')  

from hashlib import sha256
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

@login_required
def submit_for_verification(request):
    if request.method == 'POST':
        pin = request.POST.get('pin')
        file = request.FILES.get('document')
        if not pin or not file:
            return JsonResponse({'status': 'error', 'message': 'PIN and Document are required.'})
        file_data = file.read()
        file_hash = hashlib.sha256(file_data).hexdigest()
        file.seek(0)
        doc = Document.objects.create(
            user=request.user,
            file=file,
            pin=pin,
            file_hash=file_hash,
            status="Pending",
            is_verification_request=True
        )
        return JsonResponse({'status': 'success', 'message': 'Verification request sent to verifier.'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request method.'})

@csrf_exempt
@login_required
def verify_record_request(request):
    # This function is deprecated and replaced by submit_for_verification
    # It was trying to create VerificationRequest objects which no longer exist
    return JsonResponse({'status': 'error', 'message': 'This endpoint is deprecated. Use submit_for_verification instead.'})

@csrf_exempt
def verify_uploaded_document(request, doc_id):
    if request.method == 'POST':
        doc = get_object_or_404(Document, id=doc_id)
        pin = doc.pin
        file_path = doc.file.path
        with open(file_path, 'rb') as f:
            file_data = f.read()
        hashcode = hashlib.sha256(file_data).hexdigest()
        key = hashlib.sha256(pin.encode()).hexdigest()
        for nl in notaryList:
            if nl[2] == hashcode and nl[5] == key:
                doc.status = "Verified"
                doc.is_verification_request = False
                doc.file_hash = hashcode
                doc.save()
                break
        else:
            doc.status = "Rejected"
            doc.save()
    return redirect('VerifyNotary')

@csrf_exempt
def reject_uploaded_document(request, doc_id):
    if request.method == 'POST':
        doc = get_object_or_404(Document, id=doc_id)
        doc.status = "Rejected"
        doc.is_verification_request = False
        doc.save()
    return redirect('VerifyNotary')

def google_signup(request):
    return redirect("https://accounts.google.com/o/oauth2/auth")

def google_login(request):
    user, _ = User.objects.get_or_create(username='google_user')
    login(request, user)
    messages.success(request, "Logged in as Google User (simulated).")
    return redirect('login.html')


User = get_user_model()

def reset_password_action(request):
    if request.method == "POST":
        email = request.POST.get("email")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        if new_password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("Login")

        try:
            user = User.objects.get(email=email)
            user.password = make_password(new_password)
            user.save()
            messages.success(request, "Password reset successful. Please log in.")
        except User.DoesNotExist:
            messages.error(request, "No user found with this email.")

        return redirect("Login")
    
def get_user_documents(request):
    user = request.user
    filter_type = request.GET.get('filter')

    if filter_type == 'pending':
        docs = Document.objects.filter(user=user, status='Pending')
    elif filter_type == 'verified':
        docs = Document.objects.filter(user=user, status__in=['Verified', 'Rejected'])
    else:
        docs = Document.objects.filter(user=user)

    doc_data = []
    for doc in docs:
        doc_data.append({
            'filename': str(doc.file),
            'timestamp': doc.timestamp.strftime("%Y-%m-%d %H:%M"),
            'status': doc.status,
            'verified_at': doc.verified_at.strftime("%Y-%m-%d %H:%M") if hasattr(doc, 'verified_at') and doc.verified_at else '',
            'verification_result': doc.status.lower()
        })

    return JsonResponse({'documents': doc_data})

from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Document

@login_required
def user_total_notaries_json(request):
    user_docs = Document.objects.filter(user=request.user)
    docs = [{
        "file": doc.file.name.split('/')[-1],
        "pin": doc.digital_pin,
        "file_hash": doc.file_hash,
        "timestamp": doc.timestamp.strftime("%Y-%m-%d %H:%M"),
        "status": doc.status
    } for doc in user_docs]
    return JsonResponse({"status": "success", "documents": docs})
@login_required
def user_verified_notaries_json(request):
    user_docs = Document.objects.filter(user=request.user, status__in=["Verified", "Rejected"])
    docs = [{
        "file": doc.file.name.split('/')[-1],
        "pin": doc.pin,
        "timestamp": doc.timestamp.strftime("%Y-%m-%d %H:%M"),
        "status": doc.status,
    } for doc in user_docs]
    return JsonResponse({"status": "success", "documents": docs})

@login_required
def user_pending_notaries_json(request):
    user_docs = Document.objects.filter(user=request.user, status="pending_verification")
    docs = [{
        "file": doc.file.name.split('/')[-1],
        "pin": doc.pin,
        "timestamp": doc.timestamp.strftime("%Y-%m-%d %H:%M"),
        "status": doc.status
    } for doc in user_docs]
    return JsonResponse({"status": "success", "documents": docs})

def all_users(request):
    """Display all registered users (admin view)"""
    users = CustomUser.objects.all().values('id', 'email', 'is_active', 'date_joined')
    
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>All Registered Users</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            h1 { color: #333; }
            table { border-collapse: collapse; width: 100%; }
            th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
            th { background-color: #4CAF50; color: white; }
            tr:nth-child(even) { background-color: #f2f2f2; }
            .total { font-weight: bold; color: #333; margin: 20px 0; }
        </style>
    </head>
    <body>
        <h1>All Registered Users</h1>
        <div class="total">Total Users: ''' + str(users.count()) + '''</div>
        <table>
            <tr>
                <th>#</th>
                <th>Email</th>
                <th>Active</th>
                <th>Date Joined</th>
            </tr>
    '''
    
    for i, user in enumerate(users, 1):
        html += f'''
            <tr>
                <td>{i}</td>
                <td>{user['email']}</td>
                <td>{"Yes" if user['is_active'] else "No"}</td>
                <td>{user['date_joined'].strftime("%Y-%m-%d %H:%M") if user['date_joined'] else "N/A"}</td>
            </tr>
        '''
    
    html += '''
        </table>
        <p><a href="/">Back to Home</a></p>
    </body>
    </html>
    '''
    return render(request, 'UserScreen.html', {'data': html})


def profile_view(request):
    return render(request, 'profile.html')


from django.contrib.auth import logout
def logout_view(request):
    logout(request)
    return redirect('index')
