from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from typing import Literal

class RuleCreate(BaseModel):
    target_url: str 
    condition_type: Literal["below", "above"]
    target_value: Decimal 
    css_selector: str | None = None  

class RuleUpdate(BaseModel):
    target_value: Decimal | None = None 
    is_active: bool | None = None 


class RuleRead(RuleCreate):
    id: int 
    is_active: bool  

    model_config = ConfigDict(from_attributes=True)
    
        

