# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 21:53:33 2025

@author: TUF GAMING
"""

values = []
for i in range(100, 301):
    s = str(i)
    if (int(s[0]) % 2 == 0) and (int(s[1]) % 2 == 0) and (int(s[2]) % 2 == 0):
        values.append(s)

print(",".join(values))
