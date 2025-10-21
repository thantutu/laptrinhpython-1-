# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 22:21:46 2025

@author: TUF GAMING
"""

def tao_TD(Max):
    d = dict()
    for i in range(1, Max + 1):
        d[i] = i ** 2
    return d

def Print_Item(TD):
    for k, v in TD.items():
        print(k, v)

def Print_key(TD):
    for k in TD.keys():
        print(k)

def Print_value(TD):
    for v in TD.values():
        print(v)

# --- Chương trình chính ---
Max = int(input("Nhập chỉ số Max: "))
TD = tao_TD(Max)

print("Các phần tử của từ điển là:")
Print_Item(TD)

print("Khóa các phần tử của từ điển:")
Print_key(TD)

print("Giá trị các phần tử của từ điển:")
Print_value(TD)
