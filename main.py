from dotenv import load_dotenv
import os
from fastapi import FastAPI,HTTPException, Header
from supabase import create_client
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from fastapi import Header
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials



security = HTTPBearer()
load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

class Signup(BaseModel):
    email: str
    password: str
class Login(BaseModel):
    email: str
    password: str


app = FastAPI()

@app.get("/")
def home():
    return {"status": "ok"}

@app.post("/auth/signup", status_code=201)
def signup(signup: Signup):
    if signup.email is not None and not signup.email.strip():
            raise HTTPException(status_code=400, detail="Email cannot be empty")
    if signup.password is not None and not signup.password.strip():
            raise HTTPException(status_code=400, detail="Password cannot be empty")
    response = supabase.auth.sign_up({
        "email": signup.email,
        "password": signup.password
    })
    return response



@app.post("/auth/login",status_code=200)
def login(login:Login):
    if login.email is not None and not login.email.strip():
            raise HTTPException(status_code=400, detail="Email cannot be empty")
    if login.password is not None and not login.password.strip():
                 raise HTTPException(status_code=400, detail="Password cannot be empty")
    try:
        response = supabase.auth.sign_in_with_password({
            "email": login.email,
            "password": login.password
        })
    except Exception:
            return JSONResponse(status_code=401, content={"error": "Invalid login credentials"})

    return response

@app.get("/public/info",status_code=200)
def public_info():
    return {"message": "Welcome stranger! This info is public."}

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        user = supabase.auth.get_user(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return user.user


@app.get("/protected/profile")
def profile(user = Depends(get_current_user)):
    return {
        "id": user.id,
        "email": user.email,
        "account_created": user.created_at
    }

@app.post("/auth/logout",status_code=204)
def logout(user = Depends(get_current_user)):
     response = supabase.auth.sign_out()

@app.get("/protected/dashboard")
def dashboard(user = Depends(get_current_user)):
    return{
         "message": f"Welcome to your dashboard, {user.email}"
    }
