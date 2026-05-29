# Phân tích và thiết kế giải pháp 
# 1. Phân tích Input / Output
# Dữ liệu đầu vào (Input):

# raw_data: Kiểu chuỗi (str), chứa thông tin của nhiều nhân viên. Các nhân viên phân tách nhau bằng dấu gạch đứng |. Các thuộc tính của một nhân viên (Mã ID, Họ tên, Số điện thoại, Phòng ban) phân tách nhau bằng dấu chấm phẩy ;.

# choice: Lựa chọn menu từ người dùng (str).

# search_id: Mã nhân viên cần tìm kiếm (str).

# Dữ liệu đầu ra (Output):

# Giao diện Menu Console tương tác liên tục.

# Báo cáo nhân sự dạng bảng căn lề vuông vức bằng kỹ thuật f-string.

# Thông tin chi tiết của nhân viên được tìm thấy hoặc thông báo lỗi tương ứng với từng Edge Case.

# 2. Đề xuất giải pháp xử lý kỹ thuật
# Cấu trúc lưu trữ: Do dữ liệu cần được chuẩn hóa ở Chức năng 2 để tái sử dụng cho Chức năng 3 (Tìm kiếm), hệ thống sẽ sử dụng một Danh sách các Từ điển (List of Dictionaries) để lưu trữ dữ liệu sau khi làm sạch. Cấu trúc này giúp việc tra cứu và quản lý dữ liệu theo cấu trúc Khóa: Giá trị trở nên tường minh.

# Xử lý Chuỗi:

# Tách danh sách nhân viên: raw_data.split("|").

# Tách thuộc tính từng nhân viên: employee.split(";").

# Làm sạch và định dạng: .strip(), .upper(), .title().

# Xử lý Số điện thoại (Bẫy 1):

# Dùng .replace("-", "") để loại bỏ tất cả dấu gạch ngang.

# Dùng phương thức .isdigit() để kiểm tra chuỗi có hoàn toàn là số hay không.

# Nếu hợp lệ, dùng kỹ thuật cắt chuỗi Slicing để thay thế: ****** + sdt[6:].

# Xử lý Tìm kiếm (Bẫy 2):

# Chuẩn hóa từ khóa nhập vào bằng .strip().upper() trước khi so sánh đối chiếu.

# SỬA LỖI: Đổi tên biến từ 'raw_date' thành 'raw_data' để đồng nhất với bên dưới
raw_data = "eMP-001;nguyen van a; 0987654321;sale|Emp-002;Tran Thi B;0912-345-678;mkt|EMP-003 ; le van C ; 0988abc123 ; IT"
cleaned_employee_list = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("=====================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == "1":
        # Hoạt động chính xác vì đã có biến raw_data
        print(f"\n[Dữ liệu gốc]:\n{raw_data}")
        
    elif choice == "2":
        cleaned_employee_list.clear()  
        raw_employees = raw_data.split("|")
        
        for item in raw_employees:
            attributes = item.split(";")
            
            if len(attributes) == 4:
                emp_id = attributes[0].strip().upper()
                name = attributes[1].strip().title()
                phone_raw = attributes[2].strip()
                department = attributes[3].strip().upper()
                
                phone_processed = phone_raw.replace("-", "") 
                
                if phone_processed.isdigit():
                    masked_phone = "******" + phone_processed[6:]
                else:
                    masked_phone = "Invalid Format"
                
                employee_dict = {
                    "id": emp_id,
                    "name": name,
                    "phone": masked_phone,
                    "department": department
                }
                cleaned_employee_list.append(employee_dict)
        
        print("\n" + "=" * 69)
        print(f"| {'MÃ ID':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10} |")
        print("=" * 69)
        for emp in cleaned_employee_list:
            print(f"| {emp['id']:<10} | {emp['name']:<20} | {emp['phone']:<15} | {emp['department']:<10} |")
        print("=" * 69)
        print(f"[*] Đã chuẩn hóa thành công {len(cleaned_employee_list)} nhân sự.")

    elif choice == "3":
        if not cleaned_employee_list:
            print("\n[Nhắc nhở] Hệ thống dữ liệu trống! Vui lòng chọn chức năng 2 để chuẩn hóa dữ liệu trước.")
            continue
            
        search_id = input("Nhập mã nhân viên cần tìm (ví dụ: emp-002): ")
        search_id_clean = search_id.strip().upper()
        
        found = False
        for emp in cleaned_employee_list:
            if emp["id"] == search_id_clean:
                print("\n--- THÔNG TIN NHÂN VIÊN TÌM THẤY ---")
                print(f" Mã nhân viên: {emp['id']}")
                print(f" Họ và tên:    {emp['name']}")
                print(f" Số điện thoại: {emp['phone']}")
                print(f" Phòng ban:    {emp['department']}")
                print("------------------------------------")
                found = True
                break  
                
        if not found:
            print(f"\n[Kết quả]: Không tìm thấy nhân viên nào có mã ID: '{search_id_clean}'")
            
    elif choice == "4":
        print("\nThoát chương trình. Hẹn gặp lại!")
        break
        
    else:
        print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại một số từ 1 đến 4!")