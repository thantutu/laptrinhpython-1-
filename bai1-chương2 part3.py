# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 21:07:45 2025

@author: TUF GAMING
"""
filename = 'alice.txt'

try:
    with open(filename) as f_obj:
        contents = f_obj.read()
except FileNotFoundError:
    msg = "File " + filename + " không tồn tại."
    print(msg)

