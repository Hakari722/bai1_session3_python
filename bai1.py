# print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")

# # Vòng lặp chạy 3 lần dể nhập Lương cho 3 nhân viên
# for employee_number in range(1, 4):

# # Khởi tạo chiếc hộp dựng tổng tiên
# total_budget = 0

# print ("Đang xử lý nhân viên số", employee_number)
# # Nhập mức Lương
# salary = int(input(" Nhập mức Lương (VNĐ): "))

# # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
# total_budget = total_budget + salary

# # Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
# print ("= KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")


# Mỗi lần lặp biến total_budget lại bị gán về 0

# code sau khi sửa
print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")
total_budget = 0
for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input("Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary
print("= KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")