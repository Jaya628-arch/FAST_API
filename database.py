# -*- coding: utf-8 -*-
"""
Created on Sat Feb 21 18:17:28 2026

@author: JAYASAKTHI
"""
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
#db_url="postgresql://postgres:Maths7*@localhost:5432/jaya"
db_url = "postgresql://postgres:Maths7%2A%40@localhost:5432/jaya"
engine=create_engine(db_url)
s1=sessionmaker(autocommit=False,autoflush=False,bind=engine)