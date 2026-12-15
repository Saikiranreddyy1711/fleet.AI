import os
from django.core.management.base import BaseCommand
from documents.models import Document
from accounts.models import User
from django.core.files import File
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Seeds the database with mock documents'

    def handle(self, *args, **kwargs):
        docs = [
            ("Insurance_Policy.pdf", "Insurance Policy"),
            ("Vehicle_Registration.pdf", "Vehicle Registration"),
            ("Driver_License.pdf", "Driver License"),
            ("Commercial_Permit.pdf", "Commercial Permit"),
            ("Safety_Certificate.pdf", "Safety Certificate")
        ]
        
        # Get a default user to assign as uploaded_by
        admin = User.objects.filter(is_superuser=True).first() or User.objects.first()
        
        for filename, category in docs:
            filepath = f"dataset/{filename}"
            if os.path.exists(filepath):
                with open(filepath, 'rb') as f:
                    doc = Document(
                        category=category,
                        expiry_date=date.today() + timedelta(days=365),
                        uploaded_by=admin
                    )
                    doc.file.save(filename, File(f), save=True)
        
        self.stdout.write(self.style.SUCCESS("Database seeded with the mock documents."))
