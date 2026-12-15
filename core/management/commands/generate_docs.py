import os
from django.core.management.base import BaseCommand
from fpdf import FPDF
from PIL import Image, ImageDraw, ImageFont

class Command(BaseCommand):
    help = 'Generates dummy PDF and JPG documents'

    def handle(self, *args, **kwargs):
        os.makedirs("dataset", exist_ok=True)
        
        docs = [
            ("Insurance_Policy", "Vehicle Insurance Document", "Policy #INS-9002934\nCoverage: Comprehensive\nValid through: 2027"),
            ("Vehicle_Registration", "State Vehicle Registration", "VIN: 1HGCM82633A004\nMake: Ford\nModel: Transit"),
            ("Driver_License", "Commercial Driver License", "Class: A\nEndorsements: T, N\nStatus: Active"),
            ("Commercial_Permit", "Interstate Commercial Permit", "USDOT Number: 1234567\nOperating Status: AUTHORIZED"),
            ("Safety_Certificate", "Annual Safety Inspection", "Inspection Date: 2026-01-15\nResult: PASS\nInspector ID: #9928")
        ]
        
        # Generate PDFs
        for doc_id, title, details in docs:
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", 'B', 24)
            pdf.cell(200, 20, txt=title, ln=True, align='C')
            
            pdf.set_font("Arial", size=14)
            pdf.ln(20)
            for line in details.split('\n'):
                pdf.cell(200, 10, txt=line, ln=True, align='L')
            
            pdf.ln(20)
            pdf.set_font("Arial", 'I', 10)
            pdf.cell(200, 10, txt="This is an officially generated dummy document for the Fleet Management System.", ln=True, align='C')
            
            pdf.output(f"dataset/{doc_id}.pdf")
            
        # Generate somewhat better Images
        for doc_id, title, details in docs:
            img = Image.new('RGB', (800, 600), color=(250, 250, 250))
            draw = ImageDraw.Draw(img)
            try:
                font_title = ImageFont.truetype("arial.ttf", 36)
                font_body = ImageFont.truetype("arial.ttf", 24)
            except IOError:
                font_title = ImageFont.load_default()
                font_body = ImageFont.load_default()
                
            draw.rectangle([(20, 20), (780, 580)], outline=(100, 100, 100), width=4)
            draw.text((50, 50), title, fill=(0, 51, 102), font=font_title)
            
            y = 150
            for line in details.split('\n'):
                draw.text((50, y), line, fill=(50, 50, 50), font=font_body)
                y += 40
                
            draw.text((50, 500), "[ MOCK DOCUMENT - FLEET SYSTEM ]", fill=(150, 150, 150), font=font_body)
            
            img.save(f"dataset/{doc_id}.jpg")
            
        self.stdout.write(self.style.SUCCESS("Generated dummy PDFs and better dummy JPGs in dataset folder."))
