from fastapi import APIRouter, HTTPException, status
from app.db.database import get_db_connection
from app.auth import verify_password, create_access_token
from datetime import timedelta
from app.schemas.token_schemas import TokenRequest # <-- Naya schema import karein

router = APIRouter()

@router.post("/token", tags=["Authentication"])
def login_for_access_token(login_data: TokenRequest): # <-- Ise badla gaya hai
    connection = get_db_connection()
    if not connection:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        # Ab hum login_data se username/password lenge
        query = "SELECT user_id, name, email, password_hash, role FROM users WHERE email = %s"
        cursor.execute(query, (login_data.username,))
        user = cursor.fetchone()

        if not user or not verify_password(login_data.password, user["password_hash"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        access_token_expires = timedelta(minutes=30)
        access_token = create_access_token(
            data={"sub": user["email"], "user_id": user["user_id"], "role": user["role"]}, 
            expires_delta=access_token_expires
        )
        
        return {"access_token": access_token,
                "token_type": "bearer",
                "user_id": user["user_id"],
                "name": user["name"],
                "role": user["role"]}

    finally:
        cursor.close()
        connection.close()