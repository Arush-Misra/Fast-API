from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from random import randrange

app = FastAPI()

my_posts = [
    {"title": "title of post1", "content": "content of post1", "id": 1},
    {"title": "favorite foods", "content": "I like pizza", "id": 2}
]


class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    ratings: Optional[int] = None


def find_post(id):
    for p in my_posts:
        if p['id'] == id:
            return p


@app.get("/")
def root():
    return {"message": "Hello World"}


@app.get("/posts")
def get_posts():
    return {"data": my_posts}


@app.get("/posts/{id}")
def get_post(id: int):
    post = find_post(id)
    return {"post detail": post}


@app.post("/posts")
def create_posts(posts: Post):
    print(posts)
    post_dict = posts.model_dump()
    post_dict['id'] = randrange(0, 1000000)
    my_posts.append(post_dict)
    return {"data": my_posts}
