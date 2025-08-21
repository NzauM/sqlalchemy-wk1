# create a class
# this class should be translated to a table
# everytime i create an instance of this class, it should be saved as a table row
# using sqlalchemy

# connect sqlalchemy to a database engine
# configure our classes to be data models
# call the create_all method on Base metadata
from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.orm import declarative_base, sessionmaker

my_engine = create_engine("sqlite:///school.db")  #create db engine, object to access db through
Base = declarative_base() #create a Base Object/Base Class/Base SuperClass/ which we will inherit in our classes to make them Data Models
session_config = sessionmaker(bind=my_engine)

my_session = session_config()

# create our classes so they can be added as tables inside school.db
class Student(Base):
    # ensure this class follows some convention so it can be translated to a table automatically.
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    course = Column(String)
    age = Column(Integer)

    def __repr__(self):
        return f'Student Name: {self.name}, Enrolled in Course: {self.course}'
    
    # def __init__(self, name):
    #     self.name = name
    #     pass

    # @classmethod
    # def create_table(cls):
    #     # method to be called to create table for every class
    #     pass
    pass

class Teacher(Base):
    __tablename__ = 'teachers'

    id = Column(Integer, primary_key=True)
    name = Column(String)

    pass

# to create this class as a table

Base.metadata.create_all(my_engine)

# all instances of this class should be saved as db records

# Sessions
# A session is like your DB workspace/ a working copy of your DB.

# Create
# access the session
# create instances of your class, add those instances to your session and commit the session
student1 = Student(name="Mercy Nzau", course="Software Engineering", age=25)
student2 = Student(name="Daudi Mkali", course="Data Science", age=25)
student3 = Student(name="Maria Mpole", course="Cyber Sec", age=25)
my_session.add(student1)
# my_session.add_all([student2,student3])
my_session.commit()
# Read
# Query Objects on our Session
# all_students = my_session.query(Student).all()
# print(all_students)
# se_students = my_session.query(Student).filter(Student.course == "Software Engineering").all()
# print(se_students)
# Update

# Delete



# print(student1.name)

# student1 = Student(name="Mercy Nzau")


