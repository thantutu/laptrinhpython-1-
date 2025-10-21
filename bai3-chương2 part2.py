# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 14:04:50 2025

@author: TUF GAMING
"""

st = input("Enter your string: ")
st_search = input(" Enter a searching string :")
if st_search in st:
    print(" A search string was found, at location :" + str(st.find(st_search)))
else:
    print("Not Found")