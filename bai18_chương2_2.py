# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 22:00:32 2025

@author: TUF GAMING
"""

# -*- coding: utf-8 -*-
"""
Đếm số chữ hoa và chữ thường trong chuỗi
"""

chuoi = input("Nhập vào một chuỗi: ")
d = {"chu_hoa": 0, "chu_thuong": 0}

for ch in chuoi:
    if ch.isupper():
        d["chu_hoa"] += 1
    elif ch.islower():
        d["chu_thuong"] += 1
    else:
        pass

print("Số chữ hoa là:", d["chu_hoa"])
print("Số chữ thường là:", d["chu_thuong"])
