from pydantic import BaseModel,EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool= Field(default=False)       
    allergies:Optional[List[str]] = Field(default=None) 
    contact_details: Dict[str, str]
    
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age >60 and 'emergency' not in model.contact_details:
            raise ValueError('Patient older than 60 must have an emergency contact')
        return model

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('upadated')

patient_info = {'name': 'vyshu','age': '65','email':'abc@icici.com','weight': 55.3,
'contact_details':{'phone':"123456"}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)
