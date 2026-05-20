break_loop = ""
while not break_loop == "n":
    amount_employee = 0
    amount_employee = int(input("Nhập số lượng nhân viên: "))
    for i in range(1, amount_employee + 1):
        print(f"Nhân viên {i}")
        name_employee = input("Tên nhân viên: ")
        day_work = int(input("Số ngày đi làm: "))
        if day_work < 20:
            evaluate = "Cần cải thiện chuyên cần"
        else:
            evaluate = "Nhân viên chuyên cần tốt"
        print(f"""
        Thông tin nhân viên:
        Tên: {name_employee}
        Số ngày đi làm: {day_work}
        {evaluate}
        """)
    break_loop = input("Tiếp tục chương trình? (y/n): ")
print("Chương trình kết thúc")