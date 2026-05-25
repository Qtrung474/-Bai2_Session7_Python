# Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
# Chuỗi (string) trong Python là kiểu dữ liệu bất biến. Lệnh .strip() trả về một chuỗi mới đã xóa khoảng trắng,
# nhưng lập trình viên không gán kết quả này lại vào biến transaction nên chuỗi gốc không hề thay đổi.
# Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?
# Chuỗi được phân tách bằng ký tự |.
# Vì sao transaction.split("-") là sai?
# Ký tự - không phải là dấu phân cách giữa các trường dữ liệu mà chỉ là một phần nằm bên trong mã khóa học 
# (PYTHON-01).
# Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?
# Lệnh split("-") sẽ chia chuỗi ban đầu thành mảng 2 phần tử: 
# ["  nguyEN vAn a | PYTHON", "01 | 15000000 | paid  "]. 
# Điều này dẫn đến việc biến parts không có đủ 4 phần tử, gây ra lỗi IndexError khi chương trình cố gắng truy 
# cập parts[2] và parts[3].
# Vì sao cần .strip() lại từng phần sau khi split()?
# Khi tách chuỗi bằng |, các khoảng trắng nằm xung quanh ký tự phân cách (
#     ví dụ: "  nguyEN vAn a ") vẫn còn được giữ lại trong từng phần tử của mảng. Cần dùng .strip() để làm sạch triệt để dữ liệu từng trường 
#     trước khi định dạng.
# Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền?
# Các phương thức định dạng chuỗi hỗ trợ phân cách hàng nghìn (ví dụ: f"{value:,}") 
# yêu cầu dữ liệu đầu vào phải mang kiểu số nguyên (int) hoặc số thực (float). Nếu để nguyên kiểu chuỗi (str), Python sẽ báo lỗi.

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()
parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print("Hoc vien:", student_name)
print("Khoa hoc:", course_code)
print(f"So tien: {amount:,} VND")
print("Trang thai:", status) 
