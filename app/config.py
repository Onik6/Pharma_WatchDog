from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

env_path = "C:/Users/Admin/Documents/Pharma_WatchDog/venv/.env"
# the original code had the env path set dinamically as ".env" but the system 
# could not find it hence I specified the path after debugging for 2+ hrs, coding is hard :)

# hard coding things like database passwords, urls and other critical variables is basically
# a recepie for disaster, ideally we want to restrict accesss to the critical variables. 
# we can set up system environment virables and check their proper variable types and 
# values (bacic validation) using the "BaseSettings" function of pydentic 
# the code below does the initialization and validation of such critical variables 

class Settings(BaseSettings):
    
    database_hostname: str 
    database_port : str
    database_password : str 
    database_name : str 
    database_username : str
    secret_key : str 
    algorithm : str 
    access_token_expire_minutes : int 

    model_config = SettingsConfigDict(env_file= env_path, env_file_encoding="utf-8")
    # the line above goes to retrieve the environment variables set in the ".env" file 
    # and then it validates the varisables as defined above.

settings = Settings()