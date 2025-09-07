from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from app.db.database import get_db_connection
import mysql.connector
from docx import Document
import os

# Naya, saaf router
router = APIRouter()

@router.get("/students/{student_id}/resume", tags=["Students"])
def generate_student_resume(student_id: int):
    # Yeh final, working code hai jo DOCX file generate karta hai
    try:
        connection = get_db_connection()
        if not connection:
            raise HTTPException(status_code=500, detail="Database connection failed")

        cursor = connection.cursor(dictionary=True)
        
        # Database se saara data fetch karein
        query_student = "SELECT u.name, u.email, s.* FROM users u JOIN students s ON u.user_id = s.student_id WHERE u.user_id = %s"
        cursor.execute(query_student, (student_id,))
        student_data = cursor.fetchone()

        if not student_data:
            raise HTTPException(status_code=404, detail="Student not found")

        cursor.execute("SELECT * FROM projects WHERE student_id = %s LIMIT 2", (student_id,))
        projects_data = cursor.fetchall()
        cursor.execute("SELECT * FROM experience WHERE student_id = %s LIMIT 1", (student_id,))
        experience_data = cursor.fetchall()

        # Template load karein
        template_path = "app/templates/resume_template.html"
        document = Document(template_path)

        # Placeholders ke liye data taiyaar karein
        replacements = {
            "{{STUDENT_NAME}}": student_data.get("name"), "{{CITY}}": student_data.get("city"),
            "{{STATE}}": student_data.get("state"), "{{PHONE_NUMBER}}": student_data.get("phone_number"),
            "{{STUDENT_EMAIL}}": student_data.get("email"), "{{LINKEDIN_PROFILE_URL}}": student_data.get("linkedin_url"),
            "{{CAREER_SUMMARY}}": student_data.get("career_summary"), "{{DEGREE_NAME}}": student_data.get("degree_name"),
            "{{COLLEGE_NAME}}": student_data.get("college_name"), "{{COLLEGE_LOCATION}}": student_data.get("college_location"),
            "{{GRADUATION_MONTH}}": student_data.get("graduation_month"), "{{GRADUATION_YEAR}}": str(student_data.get("graduation_year", "")),
            "{{GPA}}": str(student_data.get("gpa", "")), "{{RELEVANT_COURSES_LIST}}": student_data.get("relevant_courses"),
            "{{LANGUAGES_LIST}}": student_data.get("programming_languages"), "{{FRAMEWORKS_LIST}}": student_data.get("frameworks_libraries"),
            "{{TOOLS_LIST}}": student_data.get("developer_tools"), "{{DATABASES_LIST}}": student_data.get("databases_list"),
        }
        
        if len(projects_data) > 0:
            replacements["{{PROJECT_TITLE_1}}"] = projects_data[0].get("title")
            replacements["{{TECHNOLOGIES_USED_1}}"] = projects_data[0].get("technologies")
            replacements["{{PROJECT_DESCRIPTION_1}}"] = projects_data[0].get("description")
        
        if len(projects_data) > 1:
            replacements["{{PROJECT_TITLE_2}}"] = projects_data[1].get("title")
            replacements["{{TECHNOLOGIES_USED_2}}"] = projects_data[1].get("technologies")
            replacements["{{PROJECT_DESCRIPTION_2}}"] = projects_data[1].get("description")

        if len(experience_data) > 0:
            replacements["{{COMPANY_NAME_1}}"] = experience_data[0].get("company_name")
            replacements["{{COMPANY_LOCATION_1}}"] = experience_data[0].get("location")
            replacements["{{JOB_TITLE_1}}"] = experience_data[0].get("job_title")
            replacements["{{START_DATE_1}}"] = experience_data[0].get("start_date")
            replacements["{{END_DATE_1}}"] = experience_data[0].get("end_date")
            replacements["{{EXPERIENCE_DESCRIPTION_1}}"] = experience_data[0].get("description")
        
        # Text replace karein
        for p in document.paragraphs:
            for key, value in replacements.items():
                if key in p.text:
                    inline = p.runs
                    for i in range(len(inline)):
                        if key in inline[i].text:
                            text = inline[i].text.replace(key, str(value or ''))
                            inline[i].text = text
        
        # File save karke download karwayein
        output_folder = "app/temp_files"
        os.makedirs(output_folder, exist_ok=True)
        docx_filename = os.path.join(output_folder, f"resume_{student_id}.docx")
        document.save(docx_filename)
        
        return FileResponse(
            docx_filename, 
            media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document', 
            filename=f"{student_data.get('name')}_Resume.docx"
        )

    except Exception as e:
        # Agar ab koi error aaye, toh is baar traceback zaroor aayega
        print(f"AN UNEXPECTED ERROR OCCURRED: {e}")
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()