from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://todo_user:your_password@localhost/my-todoapp:latest"

engine = create_engine(DATABASE_URL)
sessionmaker = sessionmaker(autocommit = False, autoFlush = False, bind = engine)
declarative_base = declarative_base()