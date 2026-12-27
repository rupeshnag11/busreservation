from fastapi import  Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from app.database import get_db
from app.models import User
from app.auth.utils import verify_token

oauth2_scheme =OAuth2PasswordBearer(tokenUrl="/auth/login")#specifies the endpoint where a client can obtain an access token.
def get_current_user(
        token=Depends(oauth2_scheme),#Depends() tells FastAPI to execute the OAuth2 security dependency.
        db:Session=Depends(get_db)
    ):
    user_id=verify_token(token)["sub"]
    user=db.query(User).filter(User.id==int(user_id)).first()
    if not user:
        raise HTTPException(status_code=401,detail="User not found")
    return user
