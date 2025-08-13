from pydantic import BaseModel

class DecryptedConfigModel(BaseModel):
    data: str
