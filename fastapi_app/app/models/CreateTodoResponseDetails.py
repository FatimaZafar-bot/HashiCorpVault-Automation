from pydantic import BaseModel
from models.Todo import Todo

class CreateTodoResponseDetails(BaseModel):
    todo: Todo
