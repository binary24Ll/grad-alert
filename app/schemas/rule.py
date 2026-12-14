from pydantic import BaseModel, ConfigDict 

class RuleCreate(BaseModel):
    target_url: str 
    condition_type: str 
    target_value: str 
    css_selector: str | None 

class RuleRead(RuleCreate):
    id: int 
    is_active: bool  
    model_config = ConfigDict(from_attributes=True)
    
        