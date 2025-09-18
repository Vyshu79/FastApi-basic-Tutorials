from pydantic import BaseModel,EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str = Annotated[str, Field(max_length=50, title ='name of the patient', description= 'give the name of the patient in less than 50 chars', examples =['vyshu','jashu'])]
    age: int = Field(gt=0, lt=120)
    email: EmailStr
    Linkedin_url: AnyUrl
    weight: float= Field(gt=0)
    married: Annotated[bool, Field(default=None, description = 'Is the paitient married or not')]
    allergies:Annotated[Optional[List[str]], Field(default=None,max_length=5)]
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('upadated')

patient_info = {'name': 'vyshu','age': '30','email':'abc@gmail.com','Linkedin_url':'http://linkedin.com/1322','weight': 55.3,
'contact_details':{'phone':"123456"} }

patient1 = Patient(**patient_info)

update_patient_data(patient1)
