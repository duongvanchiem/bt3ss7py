while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn: ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    choice = int(choice)
    if choice == 1:
        print("Dữ liệu gốc:")
        print(raw_data)
    elif choice == 2:
        employees = raw_data.strip().split(";")
        print("===== BÁO CÁO NHÂN VIÊN =====")
        print(f"{'ID':<12}{'HỌ TÊN':<20}{'PHÒNG BAN':<15}{'SỐ ĐIỆN THOẠI'}")
        for emp in employees:
            emp = emp.strip()
            if emp == "":
          continue
            parts = emp.split("|")
            emp_id = parts[0].strip().upper()
            full_name = parts[1].strip().title()
            department = parts[2].strip().upper()
            phone = parts[3].strip()
            phone = phone.replace("-", "")
            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"
            print(f"{emp_id:<12}{full_name:<20}{department:<15}{phone}")
    elif choice == 3:
        search_id = input("Nhập mã nhân viên cần tìm: ")
        search_id = search_id.strip().upper()
        employees = raw_data.strip().split(";")
        found = False
        for emp in employees:
            emp = emp.strip()
            if emp == "":
            continue
            parts = emp.split("|")
            emp_id = parts[0].strip().upper()
            if emp_id == search_id:
                full_name = parts[1].strip().title()
                department = parts[2].strip().upper()
                phone = parts[3].strip().replace("-", "")
                if phone.isdigit():
                    phone = "******" + phone[6:]
                else:
                    phone = "Invalid Format"
                print("Đã tìm thấy nhân viên:")
                print(emp_id, "|", full_name, "|", department, "|", phone)
                found = True
                break
        if found == False:
            print("Không tìm thấy nhân viên")
    elif choice == 4:
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")