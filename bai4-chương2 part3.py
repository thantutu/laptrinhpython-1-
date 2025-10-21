import zipfile

# Nén file
def zip_files():
    with zipfile.ZipFile('data.zip', 'w') as zipf:
        zipf.write('f1.txt')
        zipf.write('f2.txt')
        print("Đã nén các file thành công vào data.zip")

# Giải nén file
def unzip_files():
    with zipfile.ZipFile('data.zip', 'r') as zipf:
        zipf.extractall('thu_muc_giai_nen')
        print("Đã giải nén thành công vào thư mục 'thu_muc_giai_nen'")

# Gọi thử
zip_files()
unzip_files()
