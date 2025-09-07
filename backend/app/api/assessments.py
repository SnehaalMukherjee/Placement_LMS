# backend/app/api/assessments.py

from fastapi import APIRouter

# Yahan router object banayein (Yeh hissa missing tha)
router = APIRouter()

# Ek sample endpoint taaki file sahi se kaam kare
@router.get("/assessments")
def get_all_assessments():
    """
    Retrieve all assessments.
    """
    # Dummy data, baad mein database se connect karein
    return [
        {"assessment_id": 101, "student_id": 1, "type": "Aptitude", "score": 88.5},
        {"assessment_id": 102, "student_id": 1, "type": "Coding", "score": 92.0}
    ]