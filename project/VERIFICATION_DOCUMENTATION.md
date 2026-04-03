# Verification System - Detailed Documentation

## Overview
The verification system in this project verifies that a document was properly notarized by comparing file hashes and PINs.

---

## Components

### 1. **Models** (Database Schema)

#### Document Model
```
- id: Primary Key
- user: ForeignKey(CustomUser) - Owner of the document
- file: FileField - The actual document file
- pin: CharField - Personal Identification Number (security key)
- file_hash: CharField(128) - SHA256 hash of file content
- status: Choice Field with options:
    * 'Notarized' - Initially created
    * 'Verified' - Successfully verified
    * 'Pending' - Waiting for verification
    * 'Rejected' - Verification failed
- timestamp: DateTimeField - When document was uploaded
- is_verification_request: Boolean - Is this a pending verification?
```

#### VerificationRequest Model
```
- user: ForeignKey(CustomUser)
- document: ForeignKey(Document)
- submitted_at: DateTimeField
- status: CharField - Pending/Verified/Rejected
- verifier: ForeignKey(Verifier) - Which verifier processed it
- response_at: DateTimeField - When verified/rejected
```

#### Verifier Model
```
- user: OneToOneField(CustomUser)
- created_at: DateTimeField
```

---

## Verification Basis & Criteria

### **Step 1: User Submits Document for Verification**

**Function:** `submit_for_verification()` (Line 814)

**Input Required:**
- PIN (Personal Identification Number)
- Document file

**Processing:**
```
1. Extract file content
2. Calculate SHA256 hash of file content
3. Create Document record with:
   - file_hash: SHA256(file_content)
   - pin: user's PIN
   - status: "pending_verification"
   - is_verification_request: True
4. Store in database
```

**Example:**
```
User uploads: contract.pdf with PIN: 1234
↓
file_hash = SHA256(contract.pdf) = "abc123xyz..."
↓
Document saved to DB
```

---

### **Step 2: Verifier Reviews Pending Documents**

**Function:** `VerifyNotary()` (Line 707)

**What Verifier Sees:**
- All documents with `is_verification_request=True` AND `status='pending_verification'`
- Shows document hash and PIN

**Processing:**
```
SELECT * FROM Document 
WHERE is_verification_request=True 
AND status='pending_verification'
```

---

### **Step 3: Verifier Performs Hash Matching**

**Function:** `VerifyNotaryAction()` (Line 722)

**Verification Logic:**

```python
pin = request.POST.get('t1')                          # Get PIN
filedata = request.FILES['t2'].read()                 # Get uploaded file
hashcode = hashlib.sha256(filedata).hexdigest()       # Calculate hash
key = hashlib.sha256(pin.encode()).hexdigest()        # Hash the PIN

matched = False
for nl in notaryList:  # Iterate through blockchain notary records
    if nl[2] == hashcode and nl[5] == key:  # Check:
        # nl[2] = file hash on blockchain
        # nl[5] = PIN key on blockchain
        matched = True
        # VERIFICATION SUCCESSFUL
        doc.status = "verified"
        doc.is_verification_request = False
        doc.save()
        break
```

**Verification Criteria (BOTH must match):**
1. **File Hash Match**: `SHA256(uploaded_file) == SHA256(original_notarized_file)`
2. **PIN Hash Match**: `SHA256(PIN) == SHA256(original_PIN)`

---

### **Step 4: Verification Result**

#### ✅ **If BOTH Match (Verification Success):**
```
- Document status → "verified"
- is_verification_request → False
- User gets notification: "Document verified successfully"
```

#### ❌ **If NO Match (Verification Failed):**
```
- Document status → "rejected"
- is_verification_request → False
- User gets notification: "Verification failed. Document is not notarized."
```

---

## Data Flow Diagram

```
┌─────────────────────┐
│  User Uploads File  │
│   + PIN            │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────────┐
│ Calculate:                      │
│ - file_hash = SHA256(file)      │
│ - pin_key = SHA256(pin)         │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│ Save to Database as:                │
│ status="pending_verification"       │
│ is_verification_request=True        │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│  Verifier Reviews Pending Docs  │
│  (VerifyNotary view)            │
└──────────┬──────────────────────┘
           │
           ▼
┌──────────────────────────────────────────┐
│ Verifier Uploads Same File + PIN         │
│ (VerifyNotaryAction)                     │
└──────────┬─────────────────────────────────┘
           │
           ▼
┌──────────────────────────────────────────┐
│ Compare Hashes:                          │
│ 1. file_hash == blockchain file_hash?    │
│ 2. pin_key == blockchain pin_key?        │
└──────────┬─────────────────────────────────┘
           │
    ┌──────┴──────┐
    │             │
    ▼             ▼
  MATCH         NO MATCH
    │             │
    ▼             ▼
┌────────┐   ┌──────────┐
│VERIFIED│   │ REJECTED │
└────────┘   └──────────┘
```

---

## Key Security Features

1. **SHA256 Hashing**: One-way cryptographic hash prevents tampering detection
2. **PIN-Based Authentication**: Only verifier with correct PIN can verify
3. **Blockchain Storage**: Notarized records stored on smart contract (immutable)
4. **Database Cross-Check**: Verifies document against blockchain records

---

## Verification States

| State | is_verification_request | status | Meaning |
|-------|----------------------|--------|---------|
| New Upload | True | pending_verification | Waiting for verifier |
| Verified | False | verified | ✅ Successfully verified |
| Rejected | False | rejected | ❌ Verification failed |
| Old Record | False | Verified/Notarized | Already processed |

---

## Example Workflow

```
STEP 1: User Registers & Uploads
Email: ashish@gmail.com
File: contract.pdf
PIN: 5678

SHA256(contract.pdf) = "hash_abc123"
SHA256("5678") = "hash_5678"

Database saved:
- file_hash: "hash_abc123"
- pin: "5678"
- status: "pending_verification"

STEP 2: File Gets Notarized
When notarized (AddNotaryAction), stored on blockchain:
- notaryList[0][2] = "hash_abc123"  (file hash)
- notaryList[0][5] = "hash_5678"    (PIN hash)

STEP 3: Verifier Reviews
Clicks "Verify" for this document
Sees: hash="hash_abc123", pin="5678"

STEP 4: Verifier Uploads File + Provides PIN
Uploads: contract.pdf (same file)
Enters PIN: 5678

System calculates:
- New hash: SHA256(contract.pdf) = "hash_abc123" ✓ MATCH
- PIN hash: SHA256("5678") = "hash_5678" ✓ MATCH

RESULT: ✅ VERIFIED
```

---

## Important Notes

1. **Exact File Match Required**: Even 1 byte difference invalidates verification
2. **PIN Must Be Exact**: Typo in PIN = verification fails
3. **Blockchain Comparison**: Verification compares against blockchain records, not database
4. **One-Time Verification**: Once verified, status changes to False for `is_verification_request`

---

## Related Functions

- `submit_for_verification()` - User submits for verification
- `VerifyNotary()` - Verifier views pending documents
- `VerifyNotaryAction()` - Verifier performs hash verification
- `AddNotaryAction()` - Notarization (adds to blockchain)
- `verify_uploaded_document()` - Alternative verification flow
