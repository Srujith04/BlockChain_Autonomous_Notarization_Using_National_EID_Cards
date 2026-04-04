# 🔗 Blockchain-Based Autonomous Notarization Using National EID Cards

> A secure, decentralized document notarization system leveraging Ethereum blockchain and National EID authentication to ensure tamper-proof, immutable record-keeping.

---

## 📌 Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Installation & Setup](#installation--setup)
- [Screenshots](#screenshots)
- [Future Scope](#future-scope)
- [Author](#author)

---

## 📖 About the Project

Traditional document notarization processes are slow, paper-heavy, and prone to fraud. This project solves that by building a **fully autonomous notarization system** that:

- Uses **National EID Cards** for identity verification
- Stores document hashes on the **Ethereum blockchain** for immutability
- Detects **duplicate submissions** automatically
- Ensures **data integrity** using SHA-256 cryptographic hashing

No central authority. No paper. No fraud. Just trustless, verifiable notarization.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🪪 **EID-Based Authentication** | PIN-based authorization tied to National EID for secure identity verification |
| 🔐 **SHA-256 Hashing** | Every document is hashed before being stored — ensuring integrity |
| ⛓️ **Blockchain Storage** | Document hashes stored on Ethereum smart contracts — tamper-proof and immutable |
| 🔍 **Duplicate Detection** | Automatically detects and rejects previously notarized documents |
| 📜 **Audit Trail** | Full history of notarized documents available on-chain |
| 🌐 **Web Interface** | Clean, user-friendly interface for uploading and verifying documents |
| 🔒 **Decentralized Verification** | Anyone can verify a document without relying on a central authority |

---

## ⚙️ How It Works

```
User uploads document
        │
        ▼
SHA-256 Hash is generated from the document
        │
        ▼
System checks Ethereum blockchain for duplicate hash
        │
   ┌────┴────┐
Already      Not Found
 Exists         │
   │            ▼
   │     User authenticates via National EID + PIN
   │            │
   │            ▼
   │     Hash is written to Ethereum Smart Contract
   │            │
   └────────────┘
        │
        ▼
Notarization Certificate Issued ✅
```

### Step-by-Step Flow

**Step 1 — Document Upload**
The user uploads a document through the web interface built with Django and HTML/CSS.

**Step 2 — Hash Generation**
The system generates a unique SHA-256 hash of the document. Even a single character change produces a completely different hash.

**Step 3 — Duplicate Check**
The Ethereum smart contract is queried to check if this hash already exists on-chain. If yes, the document is flagged as already notarized.

**Step 4 — EID Authentication**
The user verifies their identity using their National EID Card and PIN. This ties the notarization to a real, verified identity.

**Step 5 — Blockchain Storage**
The document hash, timestamp, and EID reference are stored permanently on the Ethereum blockchain via a smart contract.

**Step 6 — Certificate Issued**
A notarization certificate is generated and the record is immutably stored on-chain forever.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Backend** | Python, Django |
| **Blockchain** | Ethereum, Solidity (Smart Contracts), Web3.py |
| **Cryptography** | SHA-256 Hashing |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Database** | MySQL / PostgreSQL |
| **Dev Tools** | Ganache (local blockchain), MetaMask, Remix IDE |

---

## 🚀 Installation & Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.8+
- Node.js & npm
- Ganache (for local Ethereum blockchain)
- MetaMask browser extension
- MySQL or PostgreSQL

---

### 1. Clone the Repository

```bash
git clone https://github.com/Srujith04/BlockChain_Autonomous_Notarization_Using_National_EID_Cards.git
cd BlockChain_Autonomous_Notarization_Using_National_EID_Cards
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
DATABASE_NAME=your_db_name
DATABASE_USER=your_db_user
DATABASE_PASSWORD=your_db_password
DATABASE_HOST=localhost
DATABASE_PORT=5432
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
```

> ⚠️ **Never commit your `.env` file to GitHub!**

### 5. Setup the Database

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Deploy the Smart Contract

- Open **Ganache** and start a local blockchain
- Open **Remix IDE** → paste the smart contract code → compile
- Deploy to the Ganache network
- Copy the **contract address** and paste it in `settings.py`

### 7. Run the Development Server

```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000`

---

## 📸 Screenshots

> _Add your screenshots in a `/screenshots` folder and update the paths below_

| Page | Preview |
|------|---------|
| 🏠 Home Page | ![Home](screenshots/home.png) |
| 📤 Document Upload | ![Upload](screenshots/upload.png) |
| ✅ Notarization Success | ![Success](screenshots/success.png) |
| 🔍 Document Verification | ![Verify](screenshots/verify.png) |
| 🪪 EID Authentication | ![EID](screenshots/eid_auth.png) |

---

## 🔮 Future Scope

- **📱 Mobile Application** — Build a mobile app for on-the-go notarization using EID card NFC scanning
- **🌍 Multi-Chain Support** — Extend beyond Ethereum to support Polygon, Hyperledger, and other blockchains for lower gas fees
- **🤖 AI-Powered Document Verification** — Use OCR and AI to auto-extract and validate document metadata before notarization
- **🏛️ Government Integration** — Integrate with official national EID databases for real-time identity verification
- **📊 Analytics Dashboard** — Admin dashboard showing notarization statistics, usage trends, and audit logs
- **🔏 Digital Signatures** — Add support for legally binding digital signatures alongside blockchain notarization
- **☁️ IPFS Storage** — Store actual documents on IPFS (decentralized storage) with only the hash on-chain

---

## 👨‍💻 Author

**Kommu Srujith**
B.Tech CSE (AI & ML) — CMR Technical Campus, Medchal

- 📧 srujith.k04@gmail.com
- 🔗 [LinkedIn](https://linkedin.com/in/srujithk)
- 🐙 [GitHub](https://github.com/Srujith04)

---

## 📄 License

This project is for academic purposes. All rights reserved © 2024 Kommu Srujith.

---

> ⭐ If you found this project useful, please consider giving it a star on GitHub!
