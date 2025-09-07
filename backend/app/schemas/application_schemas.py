from pydantic import BaseModel

class ApplicationCreate(BaseModel):
    student_id: int
    job_id: int

class Application(ApplicationCreate):
    app_id: int
    status: str

    class Config:
        from_attributes = True

class ApplicationWithJobInfo(Application):
    company: str
    role: str
    class Config:
        from_attributes = True

