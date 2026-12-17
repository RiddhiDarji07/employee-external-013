from fastapi import FastAPI
from routes.Emp_Route import Router

app = FastAPI()

app.include_router(Router)

# #pip install -r requirements.txt

# #uvicorn main:app --reload