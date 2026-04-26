# -*- coding: utf-8 -*-
"""
Created on Sat Feb 21 12:44:25 2026

@author: JAYASAKTHI
"""
from pydantic import BaseModel
class Product2(BaseModel):
    id: int
    name: str
    description:  str
    price: float
    quantity: int
    """
    
    def __init__(self,id:int, name:str, description:str, price:float, quantity:int):
        self.id=id
        self.name=name
        self.description=description
        self.price=price
        self.quantity=quantity
        """
        