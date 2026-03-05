from sqlalchemy import select
from app.account.models import *
from app.schemas.parent import *
from app.schemas.student import *
from app.schemas.teacher import *
from app.schemas.classroom import *
from app.schemas.grade import *
from app.schemas.course import *
from app.schemas.exam import *
from app.schemas.exam_result import *
from app.schemas.attendance import *
from app.db.config import SessionDep
from sqlalchemy.ext.asyncio import AsyncSession

async  def create_parent(db:AsyncSession,data:ParentCreate):
    parent=Parent(**data.model_dump())
    db.add(parent)
    await db.commit()
    await db.refresh(parent)
    return parent
async def get_parent_by_id(db:AsyncSession,parent_id:int):
    result=await db.execute(select(Parent).where(Parent.parent_id==parent_id))
    return result.scalar_one_or_none()
async def get_all_parents_list(db:SessionDep):
    result=await db.execute(select(Parent))
    return result.scalars().all()
async def update_parent(db: AsyncSession, parent_id: int, data: ParentUpdate):
    result = await db.execute(select(Parent).where(Parent.parent_id == parent_id))
    parent = result.scalar_one_or_none()
    if parent is None:
        return None
    if data.email is not None:
        parent.email = data.email
    if data.password is not None:
        parent.password = data.password
    if data.first_name is not None:
        parent.first_name = data.first_name
    if data.last_name is not None:
        parent.last_name = data.last_name
    if data.date_of_birth is not None:
        parent.date_of_birth = data.date_of_birth
    if data.mobile is not None:
        parent.mobile = data.mobile
    if data.status is not None:
        parent.status = data.status
    if data.last_login is not None:
        parent.last_login = data.last_login
    await db.commit()
    await db.refresh(parent)
    return parent
async def delete_parent(db: AsyncSession, parent_id: int):
    result = await db.execute(select(Parent).where(Parent.parent_id == parent_id))
    parent = result.scalar_one_or_none()
    if not parent:
        return None
    await db.delete(parent)
    await db.commit()
    return parent

##<<<<<<<<<<<<<<<<<<<<<<<<<<STUDENT_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

async def create_student(session: AsyncSession, data):
    student = Student(**data.model_dump())
    session.add(student)
    await session.commit()
    await session.refresh(student)
    return student
async def get_student_by_id(session: AsyncSession, student_id: int):
    return await session.get(Student, student_id)
async def get_all_students(session: AsyncSession):
    result = await session.execute(select(Student))
    return result.scalars().all()
async def update_student(db: AsyncSession, student_id: int, data: StudentUpdate):
    student = await db.get(Student, student_id)
    if not student:
        return None
    if data.email is not None:
        student.email = data.email
    if data.password is not None:
        student.password = data.password
    if data.first_name is not None:
        student.first_name = data.first_name
    if data.last_name is not None:
        student.last_name = data.last_name
    if data.date_of_birth is not None:
        student.date_of_birth = data.date_of_birth
    if data.mobile is not None:
        student.mobile = data.mobile
    if data.date_of_join is not None:
        student.date_of_join = data.date_of_join
    if data.status is not None:
        student.status = data.status
    await db.commit()
    await db.refresh(student)
    return student
async def delete_student(session: AsyncSession, student_id: int):
    student = await session.get(Student, student_id)
    if not student:
        return False
    await session.delete(student)
    await session.commit()
    return True


##<<<<<<<<<<<<<<<<<<<<<<<<<<TEACHER_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>


async def create_teacher(db: AsyncSession, data: TeacherCreate):
    teacher = Teacher(**data.model_dump())
    db.add(teacher)
    await db.commit()
    await db.refresh(teacher)
    return teacher
async def get_teacher_by_id(db: AsyncSession, teacher_id: int):
    result = await db.execute(select(Teacher).where(Teacher.teacher_id == teacher_id))
    teacher = result.scalar_one_or_none()
    return teacher
async def get_all_teachers(db: AsyncSession):
    result = await db.execute(select(Teacher))
    return result.scalars().all()
async def update_teacher(db: AsyncSession, teacher_id: int, data: TeacherUpdate):
    teacher = await db.get(Teacher, teacher_id)
    if not teacher:
        return None
    if data.email is not None:
        teacher.email = data.email
    if data.password is not None:
        teacher.password = data.password
    if data.first_name is not None:
        teacher.first_name = data.first_name
    if data.last_name is not None:
        teacher.last_name = data.last_name
    if data.date_of_birth is not None:
        teacher.date_of_birth = data.date_of_birth
    if data.mobile is not None:
        teacher.mobile = data.mobile
    if data.status is not None:
        teacher.status = data.status
    if data.last_login is not None:
        teacher.last_login = data.last_login
    await db.commit()
    await db.refresh(teacher)
    return teacher
async def delete_teacher(db: AsyncSession, teacher_id: int):
    teacher = await db.get(Teacher, teacher_id)
    if not teacher:
        return None
    await db.delete(teacher)
    await db.commit()
    return teacher

##<<<<<<<<<<<<<<<<<<<<<<<<<<CLASSROOM_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

async def create_classroom(db: AsyncSession, data: ClassroomCreate):
    classroom = Classroom(year=data.year,grade_id=data.grade_id,section=data.section,teacher_id=data.teacher_id,
        status=data.status,remarks=data.remarks)
    db.add(classroom)
    await db.commit()
    await db.refresh(classroom)
    return classroom
async def get_all_classrooms(db: AsyncSession):
    result = await db.execute(select(Classroom))
    return result.scalars().all()
async def get_classroom_by_id(db: AsyncSession, classroom_id: int):
    return await db.get(Classroom, classroom_id)
async def update_classroom(db: AsyncSession, classroom_id: int, data: ClassroomUpdate):
    classroom = await db.get(Classroom, classroom_id)
    if not classroom:
        return None
    if data.year:
        classroom.year = data.year
    if data.grade_id:
        classroom.grade_id = data.grade_id
    if data.section:
        classroom.section = data.section
    if data.teacher_id:
        classroom.teacher_id = data.teacher_id
    if data.status is not None:
        classroom.status = data.status
    if data.remarks:
        classroom.remarks = data.remarks
    await db.commit()
    await db.refresh(classroom)
    return classroom
async def delete_classroom(db: AsyncSession, classroom_id: int):
    classroom = await db.get(Classroom, classroom_id)
    if not classroom:
        return None
    await db.delete(classroom)
    await db.commit()
    return {"message": "Classroom deleted"}

##<<<<<<<<<<<<<<<<<<<<<<<<<<GRADE_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

async def create_grade(db: AsyncSession, data: GradeCreate):
    grade = Grade(**data.model_dump())
    db.add(grade)
    await db.commit()
    await db.refresh(grade)
    return grade
async def get_grade_by_id(db: AsyncSession, grade_id: int):
    result = await db.execute(select(Grade).where(Grade.grade_id == grade_id))
    return result.scalar_one_or_none()
async def get_all_grades(db: AsyncSession):
    result = await db.execute(select(Grade))
    return result.scalars().all()
async def update_grade(db: AsyncSession, grade_id: int, data: GradeUpdate):
    grade = await db.get(Grade, grade_id)
    if not grade:
        return None
    if data.name is not None:
        grade.name = data.name
    if data.description is not None:
        grade.description = data.description
    await db.commit()
    await db.refresh(grade)
    return grade
async def delete_grade(db: AsyncSession, grade_id: int):
    grade = await db.get(Grade, grade_id)
    if not grade:
        return None
    await db.delete(grade)
    await db.commit()
    return grade

##<<<<<<<<<<<<<<<<<<<<<<<<<<Course_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

async def create_course(db: AsyncSession, data: CourseCreate):
    course = Course(**data.model_dump())
    db.add(course)
    await db.commit()
    await db.refresh(course)
    return course
async def get_all_courses(db: AsyncSession):
    result = await db.execute(select(Course))
    return result.scalars().all()
async def get_course_by_id(db: AsyncSession, course_id: int):
    result = await db.execute(select(Course).where(Course.course_id == course_id))
    return result.scalar_one_or_none()
async def update_course(db: AsyncSession, course_id: int, data: CourseUpdate):
    course = await db.get(Course, course_id)
    if not course:
        return None
    if data.name is not None:
        course.name = data.name
    if data.description is not None:
        course.description = data.description
    if data.grade_id is not None:
        course.grade_id = data.grade_id
    await db.commit()
    await db.refresh(course)
    return course
async def delete_course(db: AsyncSession, course_id: int):
    course = await db.get(Course, course_id)
    if not course:
        return None
    await db.delete(course)
    await db.commit()
    return course

##<<<<<<<<<<<<<<<<<<<<<<<<<<EXAM_TYPE_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

async def create_exam_type(db, data):
    exam_type = ExamType(name=data.name,description=data.description)
    db.add(exam_type)
    await db.commit()
    await db.refresh(exam_type)
    return exam_type
async def get_all_exam_types(db):
    result = await db.execute(select(ExamType))
    return result.scalars().all()
async def get_exam_type_by_id(db, exam_type_id):
    exam_type = await db.get(ExamType, exam_type_id)
    return exam_type
async def update_exam_type(db, exam_type_id, data):
    exam_type = await db.get(ExamType, exam_type_id)
    if not exam_type:
        return None
    if data.name is not None:
        exam_type.name = data.name
    if data.description is not None:
        exam_type.description = data.description
    await db.commit()
    await db.refresh(exam_type)
    return exam_type
async def delete_exam_type(db, exam_type_id):
    exam_type = await db.get(ExamType, exam_type_id)
    if not exam_type:
        return None
    await db.delete(exam_type)
    await db.commit()
    return exam_type

##<<<<<<<<<<<<<<<<<<<<<<<<<<EXAM_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>


async def create_exam(db, data):
    exam = Exam(exam_type_id=data.exam_type_id,name=data.name,start_date=data.start_date)
    db.add(exam)
    await db.commit()
    await db.refresh(exam)
    return exam
async def get_all_exams(db):
    result = await db.execute(select(Exam))
    return result.scalars().all()
async def get_exam_by_id(db, exam_id):
    exam = await db.get(Exam, exam_id)
    return exam
async def update_exam(db, exam_id, data):
    exam = await db.get(Exam, exam_id)
    if not exam:
        return None
    if data.exam_type_id is not None:
        exam.exam_type_id = data.exam_type_id
    if data.name is not None:
        exam.name = data.name
    if data.start_date is not None:
        exam.start_date = data.start_date
    await db.commit()
    await db.refresh(exam)
    return exam
async def delete_exam(db, exam_id):
    exam = await db.get(Exam, exam_id)
    if not exam:
        return None
    await db.delete(exam)
    await db.commit()
    return exam

##<<<<<<<<<<<<<<<<<<<<<<<<<<EXAM_RESULT_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

async def create_exam_result(db, data):
    result = ExamResult(exam_id=data.exam_id,student_id=data.student_id,course_id=data.course_id,
        marks=data.marks)
    db.add(result)
    await db.commit()
    await db.refresh(result)
    return result
async def get_all_exam_results(db):
    result = await db.execute(select(ExamResult))
    return result.scalars().all()
async def get_exam_result_by_id(db, exam_result_id):
    result = await db.get(ExamResult, exam_result_id)
    return result
async def update_exam_result(db, exam_result_id, data):
    result = await db.get(ExamResult, exam_result_id)
    if not result:
        return None
    if data.exam_id is not None:
        result.exam_id = data.exam_id
    if data.student_id is not None:
        result.student_id = data.student_id
    if data.course_id is not None:
        result.course_id = data.course_id
    if data.marks is not None:
        result.marks = data.marks
    await db.commit()
    await db.refresh(result)
    return result
async def delete_exam_result(db, exam_result_id):
    result = await db.get(ExamResult, exam_result_id)
    if not result:
        return None
    await db.delete(result)
    await db.commit()
    return result

##<<<<<<<<<<<<<<<<<<<<<<<<<<ATTENDANCE_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
async def create_attendance(db, data):
    attendance = Attendance(attendance_date=data.attendance_date,student_id=data.student_id,
        status=data.status,remarks=data.remarks)
    db.add(attendance)
    await db.commit()
    await db.refresh(attendance)
    return attendance
async def get_all_attendance(db):
    result = await db.execute(select(Attendance))
    return result.scalars().all()
async def get_attendance_by_id(db, attendance_id):
    attendance = await db.get(Attendance, attendance_id)
    return attendance
async def update_attendance(db, attendance_id, data):
    attendance = await db.get(Attendance, attendance_id)
    if not attendance:
        return None
    if data.attendance_date is not None:
        attendance.attendance_date = data.attendance_date
    if data.student_id is not None:
        attendance.student_id = data.student_id
    if data.status is not None:
        attendance.status = data.status
    if data.remarks is not None:
        attendance.remarks = data.remarks
    await db.commit()
    await db.refresh(attendance)
    return attendance
async def delete_attendance(db, attendance_id):
    attendance = await db.get(Attendance, attendance_id)
    if not attendance:
        return None
    await db.delete(attendance)
    await db.commit()
    return attendance
##<<<<<<<<<<<<<<<<<<<<<<<<<<CLASSROOM_STUDENT_CRUD>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

async def create_classroom_student(db, data):
    classroom_student = ClassroomStudent(classroom_id=data.classroom_id,student_id=data.student_id)
    db.add(classroom_student)
    await db.commit()
    await db.refresh(classroom_student)
    return classroom_student
async def get_all_classroom_students(db):
    result = await db.execute(select(ClassroomStudent))
    return result.scalars().all()
async def get_classroom_student_by_id(db, classroom_student_id):
    classroom_student = await db.get(ClassroomStudent, classroom_student_id)
    return classroom_student
async def update_classroom_student(db, classroom_student_id, data):
    classroom_student = await db.get(ClassroomStudent, classroom_student_id)
    if not classroom_student:
        return None
    if data.classroom_id is not None:
        classroom_student.classroom_id = data.classroom_id
    if data.student_id is not None:
        classroom_student.student_id = data.student_id
    await db.commit()
    await db.refresh(classroom_student)
    return classroom_student
async def delete_classroom_student(db, classroom_student_id):
    classroom_student = await db.get(ClassroomStudent, classroom_student_id)
    if not classroom_student:
        return None
    await db.delete(classroom_student)
    await db.commit()
    return classroom_student
