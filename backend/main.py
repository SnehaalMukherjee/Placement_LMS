from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import students, jobs, applications, assessments, login, users

app = FastAPI(title="Placement Assistance System API")

# Configure CORS (Cross-Origin Resource Sharing)
# This allows the React frontend to communicate with this backend.
origins = [
    "http://localhost:3000", # The default port for React dev server
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(students.router, prefix="/api/v1", tags=["Students"])
app.include_router(jobs.router, prefix="/api/v1", tags=["Jobs"])
app.include_router(applications.router, prefix="/api/v1", tags=["Applications"])
app.include_router(assessments.router, prefix="/api/v1", tags=["Assessments"])
app.include_router(login.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")





@app.get("/")
def read_root():
    return {"message": "Welcome to the Placement Assistance System API"}