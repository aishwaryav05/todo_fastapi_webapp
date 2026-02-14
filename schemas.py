from pydantic import BaseModel
# the pydantic does the data validation,parsing etc

class TodoBase(BaseModel):
    # the above is request
    title: str
    description: str| None = None
    completed: bool = False

class TodoCreate(TodoBase):  
    # this class is for creating data
    pass 

class Todo(TodoBase):
    id: int
    class config:
        orm_mode = True 

# the above class is for response and it inherits from the Request class(Todobase) and give extra id. Then config is a nested class that converts the response which is in python objects into json data which are done by orm(Object relational mapping)