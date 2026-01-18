import json
import random
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

def generate_dataset_with_ground_truth(pdf_name, json_name, num_items=100):
    doc = SimpleDocTemplate(pdf_name, pagesize=letter)
    elements = []
    styles = getSampleStyleSheet()
    
    
    elements.append(Paragraph("Invoice: RXC-101", styles['Title']))
    elements.append(Spacer(1, 12))

    
    table_data = [["Item Code", "Description", "Delivery Date", "Qty", "Unit Price", "Total"]]
    ground_truth = []

    services = ["Cloud Support", "Maintenance", "System Patching", "Consultancy"]

    for i in range(num_items):
        item_code = f"PART-{1000+i}"
        desc = f"{random.choice(services)} - Instance {i}"
        date = f"2024-03-{random.randint(1, 28):02d}"
        qty = random.randint(1, 10)
        price = random.randint(50, 500)
        total = qty * price
        
        
        table_data.append([item_code, desc, date, str(qty), f"${price}", f"${total}"])
        
        
        ground_truth.append({
            "item_code": item_code,
            "description": desc,
            "delivery_date": date,
            "quantity": qty,
            "unit_price": price,
            "total_amount": total,
            "invoice_id": "RXC-101"
        })

    
    t = Table(table_data, repeatRows=1)
    t.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 0.5, colors.grey), ('FONTSIZE', (0,0), (-1,-1), 8)]))
    elements.append(t)
    doc.build(elements)

    
    with open(json_name, 'w') as f:
        json.dump(ground_truth, f, indent=4)
    
    print(f"تم توليد الملفات:\n1. {pdf_name} (للاختبار)\n2. {json_name} (للمقارنة والتقييم)")

generate_dataset_with_ground_truth("test_invoice.pdf", "ground_truth.json")