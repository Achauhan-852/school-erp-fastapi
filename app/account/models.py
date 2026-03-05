from sqlalchemy import Integer, String, Date, Boolean,DateTime,ForeignKey
from app.db.config import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date,datetime
from sqlalchemy.dialects.mysql import YEAR

class Parent(Base):
    __tablename__ = "parents"
    parent_id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    email:Mapped[str]=mapped_column(String(45),nullable=False,unique=True)
    password:Mapped[str]=mapped_column(String(255),nullable=False)
    first_name: Mapped[str] = mapped_column(String(45))
    last_name: Mapped[str] = mapped_column(String(45))
    date_of_birth:Mapped[date] = mapped_column(Date)
    mobile: Mapped[str] = mapped_column(String(15))
    status:Mapped[bool] = mapped_column(Boolean,default=True)
    last_login:Mapped[datetime]= mapped_column(DateTime,nullable=True)
    students = relationship("Student", back_populates="parent")

class Teacher(Base):
    __tablename__ = "teachers"
    teacher_id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    email:Mapped[str]=mapped_column(String(45),nullable=False,unique=True)
    password:Mapped[str]=mapped_column(String(255),nullable=False)
    first_name: Mapped[str] = mapped_column(String(45))
    last_name: Mapped[str] = mapped_column(String(45))
    date_of_birth:Mapped[date] = mapped_column(Date)
    mobile: Mapped[str] = mapped_column(String(15))
    status:Mapped[bool] = mapped_column(Boolean,default=True)
    last_login:Mapped[datetime]= mapped_column(DateTime,nullable=True)
    classrooms = relationship("Classroom", back_populates="teacher")

class Student(Base):
    __tablename__ = "students"
    student_id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    parent_id: Mapped[int] = mapped_column(ForeignKey("parents.parent_id"))
    email:Mapped[str]=mapped_column(String(45),nullable=False,unique=True)
    password:Mapped[str]=mapped_column(String(255),nullable=False)
    first_name: Mapped[str] = mapped_column(String(45))
    last_name: Mapped[str] = mapped_column(String(45))
    date_of_birth:Mapped[date] = mapped_column(Date)
    mobile: Mapped[str] = mapped_column(String(15))
    date_of_join: Mapped[date] = mapped_column(Date)
    status:Mapped[bool] = mapped_column(Boolean,default=True)
    last_login:Mapped[datetime]= mapped_column(DateTime,nullable=True)
    parent = relationship("Parent", back_populates="students")
    attendances = relationship("Attendance", back_populates="student")
    classroom_links = relationship("ClassroomStudent", back_populates="student")
    exam_results = relationship("ExamResult", back_populates="student")


class Grade(Base):
    __tablename__ = "grades"
    grade_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(15))
    description : Mapped[str] = mapped_column(String(255), nullable=True)
    classrooms = relationship("Classroom", back_populates="grade")
    courses = relationship("Course", back_populates="grade")

class ExamType(Base):
    __tablename__ = "exam_types"
    exam_type_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(15))
    description : Mapped[str] = mapped_column(String(255), nullable=True)
    exams = relationship("Exam", back_populates="exam_type")

class Classroom(Base):
    __tablename__ = "classrooms"
    classroom_id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    year: Mapped[int] = mapped_column(YEAR)
    grade_id:Mapped[int]=mapped_column(ForeignKey("grades.grade_id"))
    teacher_id: Mapped[int] = mapped_column(ForeignKey("teachers.teacher_id"))
    section: Mapped[str] = mapped_column(String(5))
    status:Mapped[bool] = mapped_column(Boolean,default=True)
    remarks: Mapped[str] = mapped_column(String(255), nullable=True)
    teacher = relationship("Teacher", back_populates="classrooms")
    grade = relationship("Grade", back_populates="classrooms")
    students = relationship("ClassroomStudent", back_populates="classroom")

class Course(Base):
    __tablename__ = "courses"
    course_id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    name:Mapped[str]=mapped_column(String(100),nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    grade_id:Mapped[int]=mapped_column(ForeignKey("grades.grade_id"))
    grade = relationship("Grade", back_populates="courses")
    exam_results = relationship("ExamResult", back_populates="course")

class Attendance(Base):
    __tablename__ = "attendances"
    attendance_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    attendance_date:Mapped[date]=mapped_column(Date)
    student_id:Mapped[int]=mapped_column(ForeignKey("students.student_id"))
    status: Mapped[bool] = mapped_column(Boolean, default=True)
    remarks: Mapped[str] = mapped_column(String(255), nullable=True)
    student = relationship("Student", back_populates="attendances")

class ClassroomStudent(Base):
    __tablename__ = "classroom_students"
    classroom_student_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    classroom_id: Mapped[int] = mapped_column(ForeignKey("classrooms.classroom_id"))
    student_id: Mapped[int] = mapped_column(ForeignKey("students.student_id"))
    student = relationship("Student", back_populates="classroom_links")
    classroom = relationship("Classroom", back_populates="students")

class Exam(Base):
    __tablename__ = "exams"
    exam_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    exam_type_id: Mapped[int] = mapped_column(ForeignKey("exam_types.exam_type_id"))
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    start_date: Mapped[date] = mapped_column(Date)
    exam_type = relationship("ExamType", back_populates="exams")
    results = relationship("ExamResult", back_populates="exam")

class ExamResult(Base):
    __tablename__ = "exam_results"
    exam_result_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    exam_id: Mapped[int] = mapped_column(ForeignKey("exams.exam_id"))
    student_id: Mapped[int] = mapped_column(ForeignKey("students.student_id"))
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.course_id"))
    marks: Mapped[str] = mapped_column(String(100), nullable=False)
    exam = relationship("Exam", back_populates="results")
    student = relationship("Student", back_populates="exam_results")
    course = relationship("Course", back_populates="exam_results")