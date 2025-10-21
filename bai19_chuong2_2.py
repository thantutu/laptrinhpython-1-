# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 22:01:34 2025

@author: TUF GAMING
"""

# Mở file văn bản
ftext = open("romeo.txt")

# Tạo từ điển đếm từ
tu_dien_cac_tu = {}
for dong in ftext:
    danh_sach_tu = dong.split()
    for tu in danh_sach_tu:
        tu_dien_cac_tu[tu] = tu_dien_cac_tu.get(tu, 0) + 1

# Chuyển sang danh sách tuple (số lần, từ)
danh_sach = []
for key, val in tu_dien_cac_tu.items():
    newtup = (val, key)
    danh_sach.append(newtup)

# Sắp xếp giảm dần theo số lần
danh_sach = sorted(danh_sach, reverse=True)

# In ra 10 từ xuất hiện nhiều nhất
for val, key in danh_sach[:10]:
    print(key, val)
