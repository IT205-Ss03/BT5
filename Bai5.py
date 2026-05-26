

is_continue = "y"

while is_continue == "y":
    print("---HR - CẬP NHẬT HỒ SƠ VÀ ĐÁNH GIÁ KPI---")
    while True:
        employee_id = input("Nhap ID nhan vien :").strip()
        if(employee_id == ""):
            print("Không duoc bo trong ID !")
        else:
            break
    
    while True:
        employee_name = input("Nhap Tên nhan vien :").strip()
        if(employee_name == ""):
            print("Không duoc bo trong tên !")
        else:
            break
        
    while True:
        employee_salary = float(input("Nhap lương nhan vien :"))
        if(employee_salary <= 0):
            print("Lương ko được âm !")
        else:
            break
        
    while True:
        employee_score = float(input("Nhap điểm KPI nhan vien :"))

        if(employee_score < 1 or employee_score > 5):
            print("Diem KPI phai trong khoảng từ 1 đến 5 ")
        else:
            break
        
    while True:
        employee_exper = int(input("Nhap năm kinh nghiệm nhan vien :"))
        
        if(employee_exper < 0):
            print("Năm KN ko dc nhỏ hơn 0")
        else:
            break
        
    print("====HỒ SƠ ĐIỆN TỬ====")
    print("ID :",employee_id)
    print("Tên :",employee_name)
    print("Lương :",employee_salary)
    print("KPI :",employee_score)
    print("Kinh nghiệm :",employee_exper, "năm")
    print("=================================")
    
    print("=============IT System Log================")
    print(f"employee_id      | {type(employee_id)}")
    print(f"employee_name    | {type(employee_name)}")
    print(f"salary           | {type(employee_salary)}")
    print(f"score            | {type(employee_score)}")
    print(f"exper            | {type(employee_exper)}")
    
    while True:
        is_continue = input("Tiếp tục nhập nhân viên khác ? [y/n]")
        if(is_continue == "y"):
            break
        if(is_continue != "n"):
            print("vui long nhap y or n")
            continue
        else:
            print("TẠM BIỆT !")
            break
        
        
        
        
    
    