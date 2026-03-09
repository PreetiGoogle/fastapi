from app.models.user import User
from passlib.context import CryptContext
from fastapi import HTTPException
from app.utils.utils import PassWord_Verify

def auth_signup_service(user,db):
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise ValueError("EMAIL_ALREADY_EXISTS")
    pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
    )
    hashed_password = pwd_context.hash(user.password)
    new_user = User(
        name = user.name,
        email = user.email,
        password = hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "status":"success",
        "data":new_user
    }



pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
   
def auth_login_service(user, db):
    # Get the user by email
    db_user = db.query(User).filter(User.email == user.email).first()
    
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Verify password
    Password_Correct =PassWord_Verify(user.password, db_user.password)
    if Password_Correct==True:     
     return {
        "status": "success",
        "data": {
            "id": db_user.id,
            "name": db_user.name,
            "email": db_user.email
        }
     }