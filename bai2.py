transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,} VND")
print("Trạng thái:", status)

'''
Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
Vì trong Python, chuỗi (str) là kiểu dữ liệu không thể thay đổi trực tiếp (immutable).
Hàm .strip() chỉ tạo ra một chuỗi mới đã được xóa khoảng trắng ở đầu và cuối, còn chuỗi gốc vẫn giữ nguyên.

Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?
Chuỗi trong bài được phân tách bằng ký tự: |

Vì sao transaction.split("-") là sai?
Vì dấu - không phải ký tự phân tách chính của dữ liệu.
Dấu - chỉ xuất hiện bên trong mã khóa học PYTHON-01.


'''
