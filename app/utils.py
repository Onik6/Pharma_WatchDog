from passlib.context import CryptContext
# i had to manually downgrade bcrypt library from latest version(5.0.0) to 
# version 4.3.0 because of a "72 bytes" error, the bcrypt algorithm is based on 
# the Blowfish block cipher which only allows a max key of 72 bytes which 
# results in a compatibility mismatch between latest passlib and bycript  

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# that basically tells our stuff to use the bcrypt library for cryptography

def hash (password : str):
    return pwd_context.hash(password)

def verify (plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)