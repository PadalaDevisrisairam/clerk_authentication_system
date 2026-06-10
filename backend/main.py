from clerk_backend_api import Clerk 

from fastapi.middleware.cors import CORSMiddleware

import os

from dotenv import load_dotenv

from fastapi import FastAPI, Header, HTTPException

import jwt
import requests


load_dotenv()
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


CLERK_SECRET_KEY = os.getenv("CLERK_SECRET_KEY")


@app.get("/")
def home():
    return {"message": "FastAPI Backend Running"}


@app.get("/protected")
async def protected_route(authorization: str = Header(None)):

    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Authorization header missing"
        )

    try:

        token = authorization.split(" ")[1]

        # Get Clerk JWKS
        jwks_url = "https://api.clerk.com/v1/jwks"

        jwks = requests.get(
            jwks_url,
            headers={
                "Authorization": f"Bearer {CLERK_SECRET_KEY}"
            }
        ).json()

        # Decode token header
        unverified_header = jwt.get_unverified_header(token)

        kid = unverified_header["kid"]

        key = None

        for jwk in jwks["keys"]:
            if jwk["kid"] == kid:
                key = jwt.algorithms.RSAAlgorithm.from_jwk(jwk)
                break

        if key is None:
            raise Exception("Public key not found")

        # Verify token
        payload = jwt.decode(
            token,
            key=key,
            algorithms=["RS256"],
            options={"verify_aud": False},
        )

        return {
            "message": "Authenticated successfully",
            "user_data": payload
        }

    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )