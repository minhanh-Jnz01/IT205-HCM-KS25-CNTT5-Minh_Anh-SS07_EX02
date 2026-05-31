# transaction.strip() không làm thay đổi chuỗi gốc
# vì strip() trả về chuỗi mới và không được gán lại

# Chuỗi giao dịch được phân tách bằng ký tự |

# transaction.split("-") không hợp lý
# vì dấu - chỉ nằm trong PYTHON-01, không phải dấu phân cách dữ liệu
# Khi split("-"), parts sẽ bị lệch:  PYTHON', '01

# Cần strip() từng phần sau khi split("|") để loại bỏ khoảng trắng thừa ở đầu và cuối dữ liệu

# Cần chuyển amount từ chuỗi sang số để tính toán hoặc định dạng tiền tệ chính xác

# print("TÊN HỌC VIÊN | MÃ KHÓA HỌC | SỐ TIỀN | TRẠNG THÁI")
transaction = "  nguYEn vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print(f"Họ tên: {student_name}" )
print(f"Khóa học: {course_code} ")
print("Số tiền:", f"{amount:,} VND")
print(f"Trạng thái: {status}")