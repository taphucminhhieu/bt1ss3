# print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# for employee_number in range(1, 4):

#     total_budget = 0

#     print("Đang xử lý nhân viên số", employee_number)
#     salary = int(input("  Nhập mức lương (VNĐ): "))

#     total_budget = total_budget + salary

# print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")

# phânn tích 
# code đang bị lỗi lặp lại  toltal_budget do đang để toltal_budget trong vòng lăp nên mỗi khi lặp lại là xếp là 0 

# để sửa lại thì cho ra ngoài 
# sửa code 
print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")
total_budget = 0
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input("  Nhập mức lương (VNĐ): "))

    total_budget = total_budget + salary

print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")
