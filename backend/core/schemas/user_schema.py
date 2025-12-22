from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Optional

class UserBase(BaseModel):
    login:str
    f_name:str
    l_name:str

class UserCreate(UserBase):
    passwd:str
    
class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)
    id:int
    