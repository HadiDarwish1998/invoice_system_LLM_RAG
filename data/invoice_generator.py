from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import random

def generate_challenge_dataset(filename, num_items=10):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    elements = []
    styles = getSampleStyleSheet()
    
    
    elements.append(Paragraph("Invoice: RXC-101", styles['Title']))
    elements.append(Paragraph("Date: March 2024", styles['Normal'])) 
    elements.append(Spacer(1, 12))

    
    data = [["Item Code", "Description", "Delivery Date", "Qty", "Unit Price", "Total"]]
    
    
    services = [
        "Cloud Hosting Support", "Database Maintenance", "General Hardware", 
        "Software Subscription", "Security Patching", "Consultancy Fee",
        "Technical Support Tier 2", "System Optimization"
    ]

    for i in range(num_items):
        service = random.choice(services)
        qty = random.randint(1, 10)
        price = random.randint(50, 500)
        data.append([
            f"PART-{1000+i}",
            f"{service} - Instance {i}",
            f"2024-03-{random.randint(1, 28):02d}", 
            str(qty),
            f"${price}",
            f"${qty * price}"
        ])
    
    
    t = Table(data, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTSIZE', (0, 0), (-1, -1), 7),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ]))
    
    elements.append(t)
    doc.build(elements)
    print(f"Done! Created {filename} with {num_items} line items across multiple pages.")

if __name__ == "__main__":
    generate_challenge_dataset("test_enterprise_invoice_small.pdf")