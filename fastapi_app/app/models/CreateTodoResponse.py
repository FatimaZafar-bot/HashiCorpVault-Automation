from pydantic import BaseModel
from models.ResponseHeader import ResponseHeader
from models.CreateTodoResponseDetails import CreateTodoResponseDetails

class CreateTodoResponse(BaseModel):
    responseHeader: ResponseHeader
    responseDetails: CreateTodoResponseDetails
