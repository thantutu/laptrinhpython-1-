# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 22:19:59 2025

@author: TUF GAMING
"""

def printValue(s1, s2): 
    len1 = len(s1) 
    len2 = len(s2) 
    if len1 > len2: 
        print("Chuỗi dài hơn:", s1) 
    elif len2 > len1: 
        print("Chuỗi dài hơn:", s2) 
    else: 
        print(s1) 
        print(s2)

st1 = input("Nhập vào chuỗi thứ nhất: ")
st2 = input("Nhập vào chuỗi thứ hai: ")
printValue(st1, st2)
