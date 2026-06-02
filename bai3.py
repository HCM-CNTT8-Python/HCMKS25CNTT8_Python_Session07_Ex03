#thuat toan:
# Bắt đầu chương trình
# Khai báo raw_data
# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn
#     Nếu lựa chọn không phải số:
#         Thông báo lỗi
#         Tiếp tục
#     Nếu lựa chọn == 1:
#         In raw_data
#     Nếu lựa chọn == 2:
#         Tách danh sách nhân viên
#         Duyệt từng nhân viên:
#             Tách thông tin theo ;
#             Chuẩn hóa dữ liệu
#             Kiểm tra số điện thoại
#             In báo cáo
#     Nếu lựa chọn == 3:
#         Nhập mã cần tìm
#         Chuẩn hóa mã tìm kiếm
#         Duyệt danh sách nhân viên:
#             Nếu ID trùng:
#                 In thông tin
#                 Đánh dấu tìm thấy
#         Nếu không tìm thấy:
#             In thông báo
#     Nếu lựa chọn == 4:
#         Thoát chương trình
#     Ngược lại:
#         Báo lỗi lựa chọn không hợp lệ

#code
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    print("\n===== HE THONG QUAN LY NHAN XU =====")
    print("1. Hien thi chuoi du lieu goc")
    print("2. Chuan hoa du lieu va in bao cao")
    print("3. Tim kiem nhan vien theo ma ID")
    print("4. Thoat chuong trinh")
    choice = input("Nhap lua chon: ").strip()
    if not choice.isdigit():
        print("Lua chon ko hop le. Vui long nhap lai!")
        continue
    choice = int(choice)
    if choice == 1:
        print("\nDu lieu goc:")
        print(raw_data)
    elif choice == 2:
        print("\n{:<12} {:<20} {:<20} {:<10}".format(
            "ID",
            "HO TEN",
            "SDT",
            "PHONG BAN"
        ))
        print("-" * 65)
        employees = raw_data.split("|")
        for employee in employees:
            parts = employee.split(";")
            if len(parts) != 4:
                continue
            employee_id = parts[0].strip().upper()
            full_name = parts[1].strip().title()
            phone = parts[2].strip()
            phone = phone.replace("-", "")
            department = parts[3].strip().upper()
            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"
            print("{:<12} {:<20} {:<20} {:<10}".format(
                employee_id,
                full_name,
                phone,
                department
            ))
    elif choice == 3:
        search_id = input("Nhap ma nhan vien can tim: ")
        search_id = search_id.strip().upper()
        found = False
        employees = raw_data.split("|")
        for employee in employees:
            parts = employee.split(";")
            if len(parts) != 4:
                continue
            employee_id = parts[0].strip().upper()
            if employee_id == search_id:
                full_name = parts[1].strip().title()
                phone = parts[2].strip()
                phone = phone.replace("-", "")
                department = parts[3].strip().upper()
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"
                print("\nThong tin nhan vien:")
                print("ID:", employee_id)
                print("Ho ten:", full_name)
                print("Sdt:", phone)
                print("Phong ban:", department)
                found = True
                break
        if not found:
            print("Ko tim thay nhan vien")
    elif choice == 4:
        print("Thoat chuong trinh")
        break
    else:
        print("Lua chon ko hop le. Vui long nhap lai!")