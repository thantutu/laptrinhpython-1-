# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 21:50:49 2025

@author: TUF GAMING
"""

j = []
for i in range(2000, 3201):
    if (i % 7 == 0) and (i % 5 != 0):
        j.append(str(i))
print(",".join(j))
