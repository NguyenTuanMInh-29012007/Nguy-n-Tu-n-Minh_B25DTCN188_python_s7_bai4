# input: cho người dùng nhập số phiếu đăng ký , không hợp lệ dừng hợp lệ thì tiếp tục cho người dùng nhập dữ liệu được phân cách nhau "|"
# trong số phiếu đó thì cắt bằng split("|") để tách sau đó validate theo dữ liệu đề bài
# các hàm theo đề bài thì validate luôn từ lúc gán cho biến mới sau khi cắt bằng split("|").(các hàm) sau đó chỉ cần đem các biến được gán đó đi xử lý validate từng dữ liệu một theo yêu cầu đề bài



numbers_voucher = int(input("Nhập số phiếu đăng ký: "))

if numbers_voucher <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ!")
else:
    for i in range(numbers_voucher):
        input_voucher = input("Nhập phiếu với định dạng (Họ tên học viên | Tên khóa học | Mã học viên | Email):  ")

        parts = input_voucher.split("|")

        if len(parts) != 4:
            print(f"Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này ({i+1})")
            continue

        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_id = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:
            print(f"Email không hợp lệ. Bỏ qua phiếu này {i+1}")
            continue

        if len(student_id) < 5:
            print(f"Mã học viên không hợp lệ. Bỏ qua phiếu này {i+1}!")
            continue

        
        code_confirm = f"{student_id}_{course_name.upper().replace(' ','-')}"

        print("------ PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA ------")
        print("Học viên: ", student_name)
        print("Khóa học: ", course_name)
        print("Mã học viên: ", student_id)
        print("Email: ", email)
        print("Mã xác nhận: ", code_confirm)