# Project Dev : Onik Chowdhury
# contact me  @ : kinochowdhury@gmail.com
# whatsapp me @ : +268 79905050

# ________________________________________________________
# useful commands, recources:
# uvicorn app.Pharma_WatchDog_main:app --reload
# the CMD command above starts our app to " live"
# http://127.0.0.1:8000 
# current postGRE admin pass: Eswatinipharma!6
# ________________________________________________________

from fastapi import FastAPI
from .import models
from .database import engine
from .Routers import post, user, auth, vote
from .config import settings

from fastapi.middleware.cors import CORSMiddleware

# models.Base.metadata.create_all(bind=engine)
# the line above is not necessary anymore as alembic now deals with the database 
# generation, versioning , etc.

app = FastAPI()

origins = ["*"]
# using the above origins list/array you can specify which domains have access to the APIs, 
# it currently has the "*" to allow all domains to acess the API, its a public service hence
# mass access is allowed 
# we can restrict access to specific domains by origins, eg origins = ["https://google.com"], 
# now only google domain has access to the api
app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers =["*"],
)
# the above code is allowing the CORS middleware to perform authentication and 
# authorization checks for the sake of security and access policy, the CORS stands for 
# Cross-Origin Resource Sharing. by default brwsers enforce a same origin policy,
# which blocks frontends from makin http requests to a backend hosted on a different URL, 
# by configuring the variables we can dictate who has access to this API service.

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)
# the above lines of code tells the main function to call the routers, 
# the routers are a collection of functions 


@app.get("/")
def root():
    return {"message": " __ Hello World :) __ "}