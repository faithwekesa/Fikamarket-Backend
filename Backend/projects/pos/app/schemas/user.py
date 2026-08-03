from pydantic import BaseModel, ConfigDict

class UserBase(BaseModel):
    username: str
    email: str
    role: str
    is_active: bool = True

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: str | None = None
    email: str | None = None
    password: str | None = None
    role: str | None = None
    is_active: bool | None = None

class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)

    user_id: int
