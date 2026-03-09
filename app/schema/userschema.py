from pydantic import BaseModel,Field,field_validator,EmailStr
from fastapi import APIRouter,Form
import re

class UserBase(BaseModel):
   name:str=Field(...)
   email:str=Field(...)
   password:str=Field(...)
   #    phone:int
class UserCreate(UserBase):
    # password:str = Field(...,min_length=6)
    @field_validator("password")
    def validate_password(cls,password):
        if not re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$", password):
            raise ValueError("Password must be at least 8 characters long and include at least one uppercase letter, one lowercase letter, one number, and one special character.")
        return password
    @field_validator("email")
    def validate_email(cls,email):
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            raise ValueError("Invalid email format")
        return email
    
    @field_validator("name")
    def validate_name(cls,name):
        if not re.match(r"^[A-Za-z]+(?: [A-Za-z]+)*$", name):
            raise ValueError("Name should be alpabhetic and maximum size should be 50")
        return name
    
class UserResponse(UserBase):
    id:int
    name:str
    email:str
    created_at:str
    updated_at:str
    class Config:
        from_attributes = True 



class UserLoginBase(BaseModel):
   email:str=Form(...)
   password:str=Form(...)


class UserLogin(UserLoginBase):
    @field_validator("password")
    def validate_password(cls,password):
        if not re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$", password):
            raise ValueError("Password must be at least 8 characters long and include at least one uppercase letter, one lowercase letter, one number, and one special character.")
        return password
    @field_validator("email")
    def validate_email(cls,email):
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            raise ValueError("Invalid email format")
        return email
    
    
   

