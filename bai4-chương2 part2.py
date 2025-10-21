# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 14:06:28 2025

@author: TUF GAMING
"""
num1 = float(input("Nhập số thứ nhất: "))
num2 = float(input("Nhập số thứ hai: "))
num3 = float(input("Nhập số thứ ba: "))

if (num1>=num2) and (num1>=num3):
    largest = num1
elif (num2>=num1) and (num2>=num3):
    largest = num2
else: 
    largest = num3
print("Số lớn nhất giữa 3 số ", num1 ,",", num2, "và", num3, "là: ", largest )