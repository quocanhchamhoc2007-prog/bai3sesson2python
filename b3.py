full_name = input("nhập họ tên bệnh nhân")
age = int(input("nhập tuổi bệnh nhân")) 
if full_name.strip() == "" or 0 < age or age > 150 :
    print("lỗi tên không để chống hoặc tuổi k hợp lệ ")
else: 
    if age < 6 : 
        print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
    elif age >= 80:
        print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
    else : 
        print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh")

#  in put vào gồm tên và tuổi 
# output là là thông báo lỗi hoặc các cấu lệnh print bên trong 

