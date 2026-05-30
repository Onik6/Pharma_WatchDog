from jose import JWTError, jwt
from datetime import datetime, timedelta
from .import schemas, database, models
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .config import settings

# this file will deal with the verification/authentication for the 
# front end and backend API. the jose library will be used to create 
# a token stracture of communication.

# first we need a secret key known only to the backend and 
# nothing else has assess to  this secret key
# the secret key will just be a random long string, even 
# a small word like "hello" would work 

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes
# the expiry time isnt working as intended [20-05-26]

oauth2_scheme = OAuth2PasswordBearer (tokenUrl='login')

def create_access_token(data: dict):
    to_encode = data.copy()

    expire =datetime.now() + timedelta(minutes= ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return encoded_jwt

def verify_access_token(token: str, credentials_exception):
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM] )
        id: str = payload.get("user_id")
        if id is None:
            raise credentials_exception
        token_data = schemas.TokenData(id= str(id))
        # token_data = schemas.TokenData(id = id)
        # the above was the original code but i keept getting errors of 
        # int to string hence I replaced the "id=id" part with "id= str(id)" 
        # the code seemes to work but i have to re-check for bugs 

    except JWTError:
        raise credentials_exception
    
    return token_data
    
def get_current_user (token: str = Depends(oauth2_scheme),
                      db: Session = Depends(database.get_db)):
    
    credentials_exception = HTTPException( status_code=status.HTTP_401_UNAUTHORIZED ,
                                           detail= f"Could not validate Credentials", 
                                           headers={"WWW-Authenticate": "Bearer"})
    
    token = verify_access_token (token, credentials_exception)
    user = db.query(models.User).filter(models.User.id == token.id).first()

    return user