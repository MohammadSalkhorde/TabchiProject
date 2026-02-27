from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey, Float, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker

Base = declarative_base()

class Category(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    type = Column(String(20)) # 'normal' or 'special'
    banner_text = Column(Text, nullable=True)
    send_interval = Column(Integer, default=30)
    join_interval = Column(Integer, default=60)
    is_active = Column(Boolean, default=True)
    accounts = relationship("Account", back_populates="category")

class Account(Base):
    __tablename__ = 'accounts'
    id = Column(Integer, primary_key=True)
    phone = Column(String(20), unique=True)
    session_name = Column(String(100))
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=True)
    status = Column(String(20), default='ready') # ready, active, restricted, banned
    api_id = Column(Integer)
    api_hash = Column(String(100))
    proxy = Column(Text, nullable=True)
    total_sends = Column(Integer, default=0)
    today_sends = Column(Integer, default=0)
    total_joins = Column(Integer, default=0)
    today_joins = Column(Integer, default=0)
    category = relationship("Category", back_populates="accounts")

engine = create_engine('sqlite:///database/tabchi.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)