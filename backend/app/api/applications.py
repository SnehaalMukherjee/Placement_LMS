from fastapi import APIRouter, HTTPException
from app.db.database import get_db_connection
from app.schemas.application_schemas import ApplicationCreate, Application
from typing import List
import mysql.connector
from typing import List 
from app.schemas.application_schemas import ApplicationWithJobInfo


router = APIRouter()


# === POST ENDPOINT: NAYI APPLICATION BANANE KE LIYE ===
@router.post("/applications", response_model=Application, status_code=201)
def create_application(application: ApplicationCreate):
    """
    Creates a new job application and saves it to the database.
    """
    connection = get_db_connection()
    if connection is None:
        raise HTTPException(status_code=500, detail="Database connection failed")

    try:
        cursor = connection.cursor(dictionary=True)
        query = "INSERT INTO applications (student_id, job_id, status) VALUES (%s, %s, %s)"
        values = (application.student_id, application.job_id, 'Applied')
        
        cursor.execute(query, values)
        connection.commit()
        
        app_id = cursor.lastrowid
        
        return {
            "app_id": app_id,
            "student_id": application.student_id,
            "job_id": application.job_id,
            "status": "Applied"
        }
    except mysql.connector.Error as err:
        connection.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to create application: {err}")
    finally:
        cursor.close()
        connection.close()


# === GET ENDPOINT: SAARI APPLICATIONS DEKHNE KE LIYE ===
@router.get("/applications", response_model=List[Application])
def get_all_applications():
    """
    Retrieve all job applications from the database.
    """
    connection = get_db_connection()
    if connection is None:
        raise HTTPException(status_code=500, detail="Database connection failed")

    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT app_id, student_id, job_id, status FROM applications")
        applications = cursor.fetchall()
        return applications
    except mysql.connector.Error as err:
        raise HTTPException(status_code=500, detail=f"Database error: {err}")
    finally:
        cursor.close()
        connection.close()


@router.get("/applications/student/{student_id}", response_model=List[ApplicationWithJobInfo])
def get_applications_by_student(student_id: int):
    connection = get_db_connection()
    if connection is None:
        raise HTTPException(status_code=500, detail="Database connection failed")

    try:
        cursor = connection.cursor(dictionary=True)
        query = """
            SELECT 
                a.app_id, a.student_id, a.job_id, a.status,
                j.company, j.role
            FROM applications AS a
            JOIN jobs AS j ON a.job_id = j.job_id
            WHERE a.student_id = %s
        """
        cursor.execute(query, (student_id,))
        applications = cursor.fetchall()
        return applications
    except mysql.connector.Error as err:
        raise HTTPException(status_code=500, detail=f"Database error: {err}")
    finally:
        cursor.close()
        connection.close()

# applications.py file ke andar

@router.get("/applications/student/{student_id}", response_model=List[ApplicationWithJobInfo])
def get_applications_by_student(student_id: int):
    
    """
    Retrieve all job applications for a specific student, including job details.
    """
    connection = get_db_connection()
    if connection is None:
        raise HTTPException(status_code=500, detail="Database connection failed")

    try:
        cursor = connection.cursor(dictionary=True)
        
        # <<< YEH JOIN WALI QUERY HONA ZAROORI HAI >>>
        query = """
            SELECT 
                a.app_id, 
                a.student_id, 
                a.job_id, 
                a.status,
                j.company, 
                j.role
            FROM applications AS a
            JOIN jobs AS j ON a.job_id = j.job_id
            WHERE a.student_id = %s
        """
        cursor.execute(query, (student_id,))
        
        applications = cursor.fetchall()
        
        return applications
    except mysql.connector.Error as err:
        raise HTTPException(status_code=500, detail=f"Database error: {err}")
    finally:
        cursor.close()
        connection.close()