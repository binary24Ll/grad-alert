from pydantic import BaseModel, ConfigDict 

class RuleCreate(BaseModel):
    target_url: str 
    condition_type: str 
    target_val: str 

class RuleRead(RuleCreate):
    id: int 
    is_activate: bool 
    model_config = ConfigDict(from_attributes=True)
    
        