import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Notary.settings')
django.setup()

from NotaryApp.models import Document
from django.utils import timezone

# Check documents
docs = Document.objects.all()
print('Total documents:', docs.count())
for doc in docs:
    print(f'ID: {doc.id}, Status: {doc.status}')
    print(f'  Timestamp: {doc.timestamp}')
    print(f'  Is verification request: {doc.is_verification_request}')
    print(f'  File hash: {doc.file_hash[:16]}...')
    print(f'  PIN: {doc.pin}')
    print('---')