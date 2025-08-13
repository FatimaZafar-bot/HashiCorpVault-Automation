from pydantic import BaseModel
from typing import List
from models.Todo import Todo

class ListAllTodosResponseDetails(BaseModel):
    todosList: List[Todo]
