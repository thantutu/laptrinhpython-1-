# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 22:03:12 2025

@author: TUF GAMING
"""

x = int(input("Nhập số cần tính giai thừa: "))

def giaithua(x):
    if x == 0:
        return 1
    return x * giaithua(x - 1)

print("Giai thừa của", x, "là:", giaithua(x))
