from fastapi import FastAPI
from app.db.config import create_tables
from contextlib import asynccontextmanager
from app.routes.parent_routes import router as parent_router
from app.routes.student_routes import router as student_router
from app.routes.teacher_routes import router as teacher_router
from app.routes.classroom_routes import router as classroom_router
from app.routes.grade_routes import router as grade_router
from app.routes.course_routes import router as course_router
from app.routes.exam_type_routes import router as exam_type_router
from app.routes.exam_routes import router as exam_router
from app.routes.exam_result_routes import router as exam_result_router
from app.routes.attendance_routes import router as attendance_router
from app.routes.classroom_student_routes import router as classroom_student_router






import app.account.models


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(parent_router)
app.include_router(student_router)
app.include_router(teacher_router)
app.include_router(classroom_router)
app.include_router(grade_router)
app.include_router(course_router)
app.include_router(exam_type_router)
app.include_router(exam_router)
app.include_router(exam_result_router)
app.include_router(attendance_router)
app.include_router(classroom_student_router)