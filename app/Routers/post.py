from sqlalchemy.orm import Session
from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from typing import List, Optional
from sqlalchemy import func
from ..import models, schemas, auth2
from ..database import get_db

router = APIRouter(
    prefix="/posts",
    tags=['Posts']
    # that prefix thing helps when the url starts with the same path which means that
    # basically you dont have to manually type the path a lot of times for each operation
    # eg = the path "/posts" can be just "/", the prefix takes the posts part out.
    # the "tags =" part helps for documentation as it seperates key functional components. 
)

@router.get("/", response_model=List[schemas.PostOut])
# @router.get("/")
def get_posts(db: Session =Depends(get_db),
              current_user : int = Depends(auth2.get_current_user),
              limit: int = 30, skip : int = 0, search : Optional[str] =""  ):
    # cursor.execute("""SELECT * FROM posts""")
    # posts= cursor.fetchall()
    # print (current_user.id)


    # posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    posts = db.query(models.Post,
                       func.count(models.Votes.post_id).label("votes")).join(
                           models.Votes,models.Votes.post_id == models.Post.id,
                           isouter=True).group_by(models.Post.id).filter(
                               models.Post.title.contains(search)).limit(limit).offset(skip).all()
    # posts = db.query(models.Post).filter(models.Post.owner_id == current_user.id).all()
    return  posts

@router.post("/", status_code=status.HTTP_201_CREATED,response_model=schemas.Response)
def create_post(post: schemas.CreatePost,
                 db: Session =Depends(get_db),
                 current_user : int = Depends(auth2.get_current_user)):
    # # there is a dictionary function in the pydentic model
    # # dictionary sends the data back to the server in a more 
    # # stractured manner allowing multiple new operations 
    # cursor.execute("""INSERT INTO posts (title, content, published)
    #                VALUES (%s, %s, %s) RETURNING * """,
    #                (post.title, post.content, post.published))
    # # the "VALUES (%s, %s, %s)" bit of code ensures that SQL injection 
    # # problems are prevented, technical term is sanitizing inputs 
    # new_post = cursor.fetchone() 
    # connection.commit()  # THIS COMMENT SECTION IS THE MANUAL SQL WAY OF DOING THINGS

    print (current_user.id)
    print(current_user.email)
    new_post= models.Post(owner_id= current_user.id, **post.model_dump())
    # the first part "owner_id= current_user.id" part tells app who the creator of a post is
    # the "**post.model_dump" part unpacks the model we made for the table for the sake of efficiency 
    # oterwise we would have to mention each field we are trying to edit, this would be 
    # inefficient in the even that our tables have more colums eg 50 colunms 
    # cosider the code "(post.title, post.content, post.published)", imagine typing 
    # that for 50 rows 

    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post 

@router.get("/{id}", response_model=schemas.PostOut)
def get_post(id: int ,db: Session =Depends(get_db),
             current_user : int = Depends(auth2.get_current_user)): # the validatin of our id as integer is necessary
    # cursor.execute("""SELECT * FROM posts WHERE id = %s""", (id,)) 
    # # insert "," b4 the previous 2 brackets, it may fix some bugs (problem identified : 12-05-26)
    # # I have no clue what the bugs are and why the "," fixes them  :)
    # # now I have a clue, it's a tuple syntex "thing" to have the comma (fixed : 14-05-26 )
    # # remember to pass the "%s" value to ensure protection vs SQL injection
    # post = cursor.fetchone()  # THIS COMMENT SECTION IS THE MANUAL SQL WAY OF DOING THINGS 
    
    # post= db.query(models.Post).filter(models.Post.id == id).first()
    post =db.query(models.Post,
                       func.count(models.Votes.post_id).label("votes")).join(
                           models.Votes,models.Votes.post_id == models.Post.id,
                           isouter=True).group_by(models.Post.id).filter(
                               models.Post.id == id).first()
    if not post:
        raise HTTPException (status_code=status.HTTP_404_NOT_FOUND, 
                             detail=f"post with id :{id} was not found")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'message': f"post with id :{id} was not found"}

    # #_________________________ incase i want to restrict access__________________
    # if post.owner_id != current_user.id:
    #     raise HTTPException(status_code= status.HTTP_403_FORBIDDEN,
    #                         detail= "Not authorised to perform requested action")
    # #____________________________________________________________________________

    return post

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_posts(id : int, db: Session =Depends(get_db),
                 current_user : int = Depends(auth2.get_current_user)):
    # cursor.execute("""DELETE FROM posts WHERE id=%s RETURNING * """, (id,))
    # deleted_post = cursor.fetchone()
    # connection.commit()  # THIS COMMENT SECTION IS THE MANUAL SQL WAY OF DOING THINGS
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail= f"post with id {id} does not exist")
    
    print (post.owner_id)
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN,
                            detail= "Not authorised to perform requested action")
    # the above if statement is supposed to check if the user in the owner of the post 
    # before granting delete functionality
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}",status_code=status.HTTP_202_ACCEPTED, response_model=schemas.Response)
def update_post(id: int, updated_post: schemas.CreatePost,
                db: Session =Depends(get_db),
                current_user : int = Depends(auth2.get_current_user)):
    # cursor.execute("""UPDATE posts  SET title =%s, content =%s, published =%s WHERE id =%s 
    #                 RETURNING * """,( post.title, post.content, post.published, id,))
    # updated_post = cursor.fetchone()
    # connection.commit()  # THIS COMMENT SECTION IS THE MANUAL SQL WAY OF DOING THINGS
    post_query =db.query(models.Post).filter(models.Post.id == id)
    post= post_query.first()
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail= f"post with id {id} does not exist")
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN,
                            detail= "Not authorised to perform requested action")
    # the above if statement is supposed to check if the user in the owner of the post 
    # before granting update functionality

    post_query.update(updated_post.model_dump(), synchronize_session=False)
    db.commit()
    return post_query.first()