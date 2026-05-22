      
branch_count = int( input( "Nhập sổ lượng chi nhánh: "))
class_count = int( input( "Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    total_students = 0
    for classroom in range(1, class_count + 1):
        student_count = int( input(f"Nhập sổ học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")

# Vì biến total_students được khởi tạo ở vòng lặp ngoài, nên mỗi lần nhập xong 1 chi nhánh đến chi nhánh tiếp thì nó không đc reset về 0
# Chi nhánh 1 nó sẽ in ra đúng là 83 
# Đến chi nhánh 2 thì nó không được reset nên nó sẽ lấy giá trị của chi nhánh 1 cộng với số học viên của chi nhánh 2 là 60 nên 
# nó hiển thị ra là 143 học viên Và nó cứ tiếp tục như thế với những chi nhánh tiếp theo


# Vậy nên chúng ta phải đặt biến bên trong vòng lặp branch để mỗi lần nhập chi nhanh mới nó reset lại về 0