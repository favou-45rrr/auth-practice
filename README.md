# Auth Practice API
A FastAPI backend demonstrating authentication with Supabase — signup, 
login, logout, and protected routes secured with a reusable dependency 
guard and JWT bearer tokens.

## Environment variables
Copy `.env.example` to `.env` and fill in your own Supabase project URL 
and anon key (find these in your Supabase dashboard under Project 
Settings → API).

## How to run
1. Install dependencies:
\`\`\`
pip install fastapi uvicorn supabase python-dotenv
\`\`\`
2. Copy `.env.example` to `.env` and fill in your real Supabase credentials
3. Run the server:
\`\`\`
uvicorn main:app --reload --port 8000
\`\`\`
4. The API will be available at http://localhost:8000

## Endpoints

| Method | Path | Auth Required | Description |
|--------|------|----------------|-------------|
| POST | /auth/signup | No | Register a new user with email and password |
| POST | /auth/login | No | Log in and receive an access token and refresh token |
| GET | /public/info | No | Public endpoint, no authentication needed |
| GET | /protected/profile | Yes | Returns the logged-in user's id, email, and account creation date |
| POST | /auth/logout | Yes | Ends the current user's session |
| GET | /protected/dashboard | Yes | Example second protected route, reusing the same auth guard |

## Swagger UI with Bearer Auth
![Swagger UI showing lock icon on protected route](swagger_auth.png)