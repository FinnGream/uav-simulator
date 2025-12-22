from pydantic import BaseModel

class AuthSchema(BaseModel):
    login: str
    passwd: str