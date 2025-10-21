# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 21:43:21 2025
@author: TUF GAMING
"""

my_str = "Hello this Is an Example With cased letters"

# Nếu muốn người dùng nhập vào thì thay bằng lệnh sau
# my_str = input("Enter a string: ")

# Tách từ trong chuỗi và lưu vào danh sách ds_tu
ds_tu = my_str.split()

# Sắp xếp các phần tử (từ) trong danh sách từ ds_tu
ds_tu.sort()

# Hiển thị các từ đã được tách và sắp xếp
print("Các từ đã được tách và sắp xếp theo Alphabet:")
for tu in ds_tu:
    print(tu)
