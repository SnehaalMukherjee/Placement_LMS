from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.db.database import get_db_connection  
from app.schemas.job_schemas import Job
from app.schemas.job_schemas import Job, JobCreate 
from app.auth import get_current_admin_user
import mysql.connector

router = APIRouter()

@router.get("/jobs", response_model=List[Job])
def get_all_jobs():
    """
    Retrieve all job postings from the database.
    """
    connection = get_db_connection()
    if connection is None:
        raise HTTPException(status_code=500, detail="Database connection failed")

    try:
        # dictionary=True se result column name ke saath milta hai
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT job_id, company, role, description, eligibility, deadline, posted_by FROM jobs ORDER BY deadline DESC")
        jobs = cursor.fetchall()
    except mysql.connector.Error as err:
        # Agar koi database error ho
        raise HTTPException(status_code=500, detail=f"Database error: {err}")
    finally:
        # Connection hamesha close karein
        cursor.close()
        connection.close()
    
    if not jobs:
        return [] 
        
    return jobs


@router.post("/jobs", response_model=Job, status_code=201, tags=["Jobs"])
def create_job(job: JobCreate, current_admin: dict = Depends(get_current_admin_user)):
    """
    Creates a new job posting. Accessible only by an admin.
    """
    connection = get_db_connection()
    if not connection:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = connection.cursor(dictionary=True)
        query = """
            INSERT INTO jobs (company, role, description, eligibility, deadline, posted_by)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        # current_admin.user_id se logged-in admin ki ID lein
        values = (job.company, job.role, job.description, job.eligibility, job.deadline, current_admin.user_id)
        
        cursor.execute(query, values)
        connection.commit()
        
        new_job_id = cursor.lastrowid
        
        # Nayi create hui job ko return karein
        return {
            "job_id": new_job_id,
            "posted_by": current_admin.user_id,
            **job.dict()
        }
    except mysql.connector.Error as err:
        connection.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {err}")
    finally:
        cursor.close()
        connection.close()