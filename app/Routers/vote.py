from sqlalchemy.orm import Session
from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from typing import List, Optional
from ..import models, schemas, auth2
from ..database import get_db

router = APIRouter(
    prefix="/vote",
    tags=['Vote']
    # that prefix thing helps when the url starts with the same path which means that
    # basically you dont have to manually type the path a lot of times for each operation
    # eg = the path "/posts" can be just "/", the prefix takes the posts part out.
    # the "tags =" part helps for documentation as it seperates key functional components. 
)

@router.post("/",status_code = status.HTTP_201_CREATED)
def vote(vote: schemas.Vote, 
         db: Session = Depends(get_db), 
         current_user: int = Depends(auth2.get_current_user)):
    
    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    if not post :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail = f" post with id {vote.post_id} does not exixt")
    
    vote_quiry = db.query(models.Votes).filter(models.Votes.post_id == vote.post_id,
                                                  models.Votes.user_id == current_user.id)
    found_vote = vote_quiry.first()

    if (vote.dir == True):
        if found_vote:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                    detail = f"user {current_user.id} has already voted on post {vote.post_id}")
        new_vote = models.Votes(post_id = vote.post_id, user_id = current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "successfully added vote"}

    else: 
        if not found_vote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                    detail = "Vote does not exixt")
        vote_quiry.delete(synchronize_session=False)
        db.commit()
        return  {"message": "successfully deleted vote"}


