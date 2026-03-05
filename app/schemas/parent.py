from pydantic import BaseModel,EmailStr
from datetime import date,datetime

class ParentCreate(BaseModel):
    email:EmailStr
    password : str
    first_name: str
    last_name: str
    date_of_birth:date
    mobile:str
    status:bool=True

class ParentUpdate(BaseModel):
    email: EmailStr | None = None
    password: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    date_of_birth: date | None = None
    mobile: str | None = None
    status: bool | None = None
    last_login: datetime | None = None


class ParentResponse(BaseModel):
    parent_id: int
    email: EmailStr
    first_name: str
    last_name: str
    date_of_birth: date
    mobile: str
    status: bool
    last_login: datetime | None

    model_config = {
        "from_attributes":True
    }