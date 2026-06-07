from sqlalchemy import Column,Integer,String,Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Project(Base):

    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String(100))
    area = Column(Float)
    total_cost = Column(Float)