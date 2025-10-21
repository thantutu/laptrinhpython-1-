# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 14:13:49 2025

@author: TUF GAMING
"""

n=int(input(" Enter an integer greater than 0 : "))
sum=0.0
for i in range(1,n+1):
    sum += float(float(i)/(i+1))
print(sum)
