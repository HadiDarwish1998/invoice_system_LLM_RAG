from pydantic import BaseModel, Field
from typing import List, Optional

class LineItem(BaseModel):
    """Schema for a single row in an invoice table."""
    item_code: Optional[str] = Field(description="The unique code/SKU for the item")
    description: str = Field(description="Full description of the product or service")
    delivery_date: Optional[str] = Field(description="Date of delivery if specified")
    quantity: float = Field(description="The number of units")
    unit_price: float = Field(description="Price per single unit")
    total_amount: float = Field(description="The total for this line item")
    page_number: int = Field(description="The page number where this item appears")

class InvoiceExtraction(BaseModel):
    """Schema for the full page extraction."""
    items: List[LineItem]