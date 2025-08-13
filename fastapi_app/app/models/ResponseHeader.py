from pydantic import BaseModel
from datetime import datetime

class ResponseHeader(BaseModel):
    requestReferenceId: str
    responseReferenceId: str
    responseDateTime: datetime
    responseCode: str
    responseMessage: str
