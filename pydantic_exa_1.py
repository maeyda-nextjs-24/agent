from pydantic import BaseModel,Field,ValidationError,field_validator,StrictInt
from pydantic import BaseModel 
from datetime import datetime
from pydantic_settings import BaseSettings


class User(BaseModel):
    id: str
    name: str
    email: str

#! Basic Example
user = User(id="1", name="Ali", email="ali@example.com")
class User2(BaseModel): 
    id: int 
    name: str

user1 = User2(id="123", name="Ali") 
print(user1)


print(user1)
print(user1.name)

class User3(BaseModel): 
    id: int 
    name: str 
    signup_ts: datetime | None = None

data = {"id": "123", "name": "Ali", "signup_ts": "2024-01-01 10:30"} 
user4 = User3(**data)

print(user4)


class User4(BaseModel):
     username: str = Field(..., min_length=3, max_length=20)
     age: int = Field(..., ge=18, le=100)

u = User4(username="Ali123", age=25) # ✅ Works
print(u)


#! Error: Input should be a valid integer, unable to parse string as an integer
dummy_user = User(id="123", name="Ahmed", email="ahmed123@gmail.com")  
print(dummy_user)

@field_validator("age")
def check_age(cls, value):
    if value < 18:
        raise ValueError("User must be 18+")
    return value
u = User4(username="Ali", age=20) # ✅ OK

class User5(BaseModel): 
    id: int 
    name: str

u1 = User5(id=1, name="Ali")

print(u1.model_dump()) # dict print(u.model_dump_json()) # JSON string


class User5(BaseModel): 
    id: int 
    name: str

try: User5(id="abc", name=123) 
except ValidationError as e: 
    print(e.errors())



from typing import Optional

class AnotherUser(BaseModel):
    id: int
    name: str
    email: Optional[str] = None

one_more_user=AnotherUser(id=2, name="Ahmed")
print(one_more_user.email)

class Model(BaseModel): 
    x: StrictInt

Model(x=123)
class User6(BaseModel): 
    full_name: str = Field(..., alias="fullName")

data = {"fullName": "Ali Khan"} 
u3 = User6(**data)

print(u3.full_name) # Ali Khan


from pydantic.dataclasses import dataclass

@dataclass 
class Item: 
    id: int 
    name: str

i = Item(id="123", name="Coffee") 
print(i) # id=123 name='Coffee'

from pydantic import BaseModel

class User7(BaseModel): 
    id: int 
    name: str

print(User7.model_json_schema())

from pydantic import TypeAdapter

ta = TypeAdapter(list[int]) 
print(ta.validate_python(["1", 2, 3]))

