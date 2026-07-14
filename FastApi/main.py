from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
    return {'message':"Welcome to FastApi"}


@app.get('/about')
def about():
    return{"message":"This is about page"}


@app.get('/users')
def users():
    return{
        "users":["Anjila","Hari","Sita"]
    }