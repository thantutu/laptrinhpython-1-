# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 23:49:36 2025

@author: TUF GAMING
"""
filename = "alice.txt"  # Tên file cần đọc

try:
    # Mở file và đọc nội dung
    with open(filename, "r", encoding="utf-8") as f_obj:
        contents = f_obj.read()

except FileNotFoundError:
    # Nếu file không tồn tại, in thông báo lỗi
    msg = "File '" + filename + "' không tồn tại."
    print(msg)

else:
    # Nếu file đọc thành công, đếm số từ
    words = contents.split()          # Tách nội dung thành các từ
    num_words = len(words)            # Đếm số từ
    print("File '" + filename + "' có " + str(num_words) + " từ.")
