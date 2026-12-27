from fastapi import Depends,HTTPException,status
from fastapi.security import HTTPBearer
from jose import jwt,JWTError
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth.utils import SECRET_KEY,ALGORITHM

security=HTTPBearer()
#HTTPBearer() is used to extract the JWT token from the HTTP request's Authorization header.

def get_current_user(
    token=Depends(security),
    db:Session=Depends(get_db)
):
    credentials_exception=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate":"Bearer"}
    )
    try:
        payload=jwt.decode(token.credentials,SECRET_KEY,algorithms=[ALGORITHM])
        user_id=payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user=db.query(User).filter(User.id==int(user_id)).first()
    if user is None:
        raise credentials_exception
    return user
