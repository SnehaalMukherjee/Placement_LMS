from fastapi import APIRouter, HTTPException, Depends
from app.db.database import get_db_connection
from app.schemas.user_schemas import UserCreate
from app.auth import get_password_hash, get_current_admin_user # Admin check function import karein
import mysql.connector
from typing import List
from app.schemas.user_schemas import UserResponse 
from app.auth import get_current_admin_user

router = APIRouter()

@router.post("/users", status_code=201, tags=["Users"])
def create_user(user: UserCreate, current_admin: dict = Depends(get_current_admin_user)):
    """
    Registers a new user (by an admin), hashes their password, and saves to the database.
    This endpoint is protected and can only be accessed by an admin.
    """
    connection = get_db_connection()
    if not connection:
        raise HTTPException(status_code=500, detail="Database connection failed")

    hashed_password = get_password_hash(user.password)

    try:
        cursor = connection.cursor()
        
        # 'users' table mein insert karein
        user_query = "INSERT INTO users (name, email, password_hash, role) VALUES (%s, %s, %s, %s)"
        user_values = (user.name, user.email, hashed_password, user.role)
        cursor.execute(user_query, user_values)
        
        new_user_id = cursor.lastrowid

        # Agar naya user student hai, toh 'students' table mein bhi entry banayein
        if user.role == 'student':
            student_query = "INSERT INTO students (student_id, skills) VALUES (%s, %s)"
            cursor.execute(student_query, (new_user_id, ''))

        connection.commit()
        return {"message": "User created successfully by admin", "user_id": new_user_id}

    except mysql.connector.Error as err:
        connection.rollback()
        if err.errno == 1062: # Duplicate entry error
            raise HTTPException(status_code=400, detail="Email already registered")
        raise HTTPException(status_code=500, detail="Database error occurred")
    finally:
        cursor.close()
        connection.close()

@router.get("/students", response_model=List[UserResponse], tags=["Users"])
def get_all_students(current_admin: dict = Depends(get_current_admin_user)):
    """
    Retrieves a list of all users with the 'student' role.
    Accessible only by an admin.
    """
    connection = get_db_connection()
    if not connection:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = connection.cursor(dictionary=True)
        query = "SELECT user_id, name, email, role FROM users WHERE role = 'student'"
        cursor.execute(query)
        students = cursor.fetchall()
        return students
    except mysql.connector.Error as err:
        raise HTTPException(status_code=500, detail="Database error occurred")
    finally:
        cursor.close()
        connection.close()
