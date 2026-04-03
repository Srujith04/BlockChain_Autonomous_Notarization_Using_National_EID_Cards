import re

def generate_reply(message):
    message = message.lower().strip()

    # Define patterns with better grouping and flexibility
    greetings_pattern = r"\b(hi|hello|hey|good (morning|afternoon|evening))\b"
    start_pattern = r"\b(get started|start|first step|how to use|begin|onboard)\b"
    notarize_pattern = r"\b(notarize|upload( a)? document|register document|save( a)? document)\b"
    verify_pattern = r"\b(verify|check( a)? document|authentic|proof|is it real|validate)\b"
    login_pattern = r"\b(eid.*(login|card)|insert card|reader not working|cannot login|can't login|login help)\b"
    blockchain_pattern = r"\b(blockchain|secure|tamper|immutable|ledger|hash|cryptography)\b"
    multiparty_pattern = r"\b(multi(-| )party|multiple signers|co-sign|joint notarization|shared notarization)\b"
    revoke_pattern = r"\b(revoke|cancel|remove|edit|update document|withdraw)\b"
    pin_pattern = r"\b(pin|security key|encryption|password|passcode|secure key)\b"
    privacy_pattern = r"\b(private|privacy|who can see|visible|public|secure|confidential)\b"
    help_pattern = r"\b(help|assist|guide|support|confused|how does it work|what now)\b"
    thanks_pattern = r"\b(thank you|thanks|appreciate|grateful)\b"
    goodbye_pattern = r"\b(bye|goodbye|exit|see you|take care)\b"

    # Smart reply logic
    if re.search(greetings_pattern, message):
        return "Hello! 👋 Welcome. I'm your virtual assistant for EID-based document notarization and verification. How can I assist you today?"

    elif re.search(start_pattern, message):
        return ("Getting started is simple! ✨\n"
                "1. Insert your EID card\n"
                "2. Login securely with your PIN\n"
                "3. Head to 'Notarize Document' section\n"
                "Would you like me to guide you step-by-step?")

    elif re.search(notarize_pattern, message):
        return ("To notarize a document: 📝\n"
                "• Log in with your EID\n"
                "• Upload your document\n"
                "• Set a PIN for encryption\n"
                "• The system will generate a blockchain record.\n"
                "Would you like detailed help with any of these steps?")

    elif re.search(verify_pattern, message):
        return ("Verifying a document is easy! 🔍\n"
                "• Open the Verification page\n"
                "• Upload your document\n"
                "• Enter the notarization PIN\n"
                "The system will check the blockchain record and confirm its authenticity.\n"
                "Need help troubleshooting a verification?")

    elif re.search(login_pattern, message):
        return ("Facing issues with EID login? 🛠️\n"
                "• Ensure the EID card is correctly inserted\n"
                "• Check if the card reader is connected\n"
                "• Confirm your browser has permission\n"
                "• Refresh the page or reinstall drivers if needed\n"
                "Would you like me to show a complete troubleshooting checklist?")

    elif re.search(blockchain_pattern, message):
        return ("Blockchain 🔗 guarantees document security by storing a cryptographic hash — not the actual file.\n"
                "Any tampering instantly invalidates the hash, ensuring integrity.\n"
                "Curious about how hashing works or blockchain benefits? I can explain!")

    elif re.search(multiparty_pattern, message):
        return ("Yes, we support multi-party notarization! 🤝\n"
                "Each authorized signer logs in separately with their EID to co-sign the document before finalizing.\n"
                "Would you like a step-by-step guide for multi-party signing?")

    elif re.search(revoke_pattern, message):
        return ("Once notarized, a document's blockchain record is permanent. 🛡️\n"
                "However, you can revoke access to it or create a new notarized version with updated content.\n"
                "Would you like me to assist you with revocation or updating a document?")

    elif re.search(pin_pattern, message):
        return ("Your PIN 🔒 acts as a personal encryption key, securing your document's integrity.\n"
                "Without it, neither notarization nor verification is possible.\n"
                "Always keep your PIN confidential! Need tips on managing your PIN securely?")

    elif re.search(privacy_pattern, message):
        return ("Your privacy is our top priority. 🛡️\n"
                "Documents are never stored on-chain — only their encrypted hashes are.\n"
                "Without the original file and PIN, the hash is meaningless.\n"
                "Would you like to learn more about our security model?")

    elif re.search(help_pattern, message):
        return ("I'm here to assist you! 🤖\n"
                "You can ask me about:\n"
                "• How to notarize or verify documents\n"
                "• Troubleshooting EID login\n"
                "• Understanding blockchain security\n"
                "Just type your question or choose a topic!")

    elif re.search(thanks_pattern, message):
        return "You're very welcome! 🙏 If you have more questions or need further help, just ask!"

    elif re.search(goodbye_pattern, message):
        return "Goodbye! 👋 Wishing you a secure and smooth notarization experience. Feel free to return anytime!"

    else:
        return ("I'm sorry, I didn't fully catch that. 🤔\n"
                "You can ask about notarizing, verifying, EID login help, blockchain security, and more.\n"
                "Could you please rephrase or choose a topic you're interested in?")
