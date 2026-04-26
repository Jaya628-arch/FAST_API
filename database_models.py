# -*- coding: utf-8 -*-
"""
Created on Sat Feb 21 21:11:59 2026

@author: JAYASAKTHI
"""
from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base
Base=declarative_base()
class Product1(Base):
    __tablename__="product"
    id=Column(Integer, primary_key=True,index=True)
    name=Column(String)
    description=Column(String)
    price=Column(Float)
    quantity=Column(Integer)
    