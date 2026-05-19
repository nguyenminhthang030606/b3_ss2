name  = input("Nhập tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))
if name.strip() == "" or age < 0 or age > 120:
    print("tên không hợp lệ hoặc tuổi không hợp lệ")
else:
    if age <= 6 :
        resault = ("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
    elif age >= 80:
        result = ("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
    else:   result = ("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
print(result)

print ("Họ tên bệnh nhân: ", name)
print ("Tuổi bệnh nhân: ", age)
print ("Kết quả: ", result)