transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# Bỏ khoảng trắng
transaction = transaction.strip()

# Bổ nhỏ chuỗi lớn thành chuỗi con có khoảng trắng hai bên ( | ), dùng parts 4 phần tử được đánh chỉ mục từ 0 đến 3
parts = transaction.split(" | ")

student_name = parts[0].title()
course_code = parts[1]

# Dùng int để ép kiểu dữ liệu, dùng format code :, tách hàng phần nghìn
amount = f"{int(parts[2]):,}"
status = parts[3].upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Sô tiên:", amount, "VND")
print("Trạng thái:", status)