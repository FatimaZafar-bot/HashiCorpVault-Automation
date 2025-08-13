from pydantic import BaseModel
from models.ResponseHeader import ResponseHeader
from models.ListAllTodosResponseDetails import ListAllTodosResponseDetails

class ListAllTodosResponse(BaseModel):
    responseHeader: ResponseHeader
    responseDetails: ListAllTodosResponseDetails
