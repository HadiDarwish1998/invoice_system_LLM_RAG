from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import json
import random

def generate_enterprise_dataset(pdf_name, json_name, total_pages=50):
    doc = SimpleDocTemplate(pdf_name, pagesize=letter)
    elements = []
    styles = getSampleStyleSheet()
    ground_truth = []
    

    invoice_id = "RXC-2024-LARGE"
    
  
    for page_num in range(1, total_pages + 1):
        elements.append(Paragraph(f"Invoice: {invoice_id}", styles['Title']))
        elements.append(Paragraph(f"Page: {page_num}", styles['Normal']))
        elements.append(Spacer(1, 12))
        
        
        page_data = [["Item Code", "Description", "Delivery Date", "Qty", "Price", "Total"]]
        
        
        for i in range(15):
            item_code = f"ID-{page_num}-{i}"
            
            desc_type = random.choice(["Maintenance Support", "System Patching", "Consultancy Service", "Hardware Replacement"])
            desc = f"{desc_type} - Batch {random.randint(100, 999)}"
            date = f"2024-03-{random.randint(1, 28):02d}" 
            qty = random.randint(1, 20)
            price = random.randint(100, 1000)
            total = qty * price
            
            page_data.append([item_code, desc, date, str(qty), f"${price}", f"${total}"])
            
            
            ground_truth.append({
                "invoice_id": invoice_id,
                "page_number": page_num,
                "item_code": item_code,
                "description": desc,
                "delivery_date": date,
                "quantity": qty,
                "unit_price": price,
                "total_amount": total
            })
        
        
        t = Table(page_data, colWidths=[60, 180, 80, 40, 60, 60])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTSIZE', (0, 0), (-1, -1), 7),
        ]))
        elements.append(t)
        elements.append(PageBreak()) 

    
    doc.build(elements)

    
    with open(json_name, 'w') as f:
        json.dump(ground_truth, f, indent=4)
    
    print(f"Done! PDF Generated with {total_pages} pages and {len(ground_truth)} items.")

generate_enterprise_dataset("huge_enterprise_invoice.pdf", "huge_ground_truth.json")