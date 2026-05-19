print("=== HỆ THỐNG NHẬP NHÂN SỰ ===")

# lặp 3 lần để nhập thông tin 3 nhân viên
for i in range(3):

    print("\nNhân viên thứ", i + 1)

    ma_nv = input("Nhập mã nhân viên: ")
    ten_nv = input("Nhập họ tên: ")
    phong_ban = input("Nhập phòng ban: ")

    # kiểm tra mã hoặc tên có rỗng hay chỉ có khoảng trắng không
    if ma_nv.strip() == "" or ten_nv.strip() == "":

        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!")
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.")

    else:
        print("\n----- HỒ SƠ NHÂN VIÊN -----")

        print("Mã nhân viên:", ma_nv)
        print("Họ tên:", ten_nv)
        print("Phòng ban:", phong_ban)

        print("---------------------------")


# thông báo hoàn thành 
print("\nĐã nhập xong 3 nhân viên.")
print("Kết thúc chương trình.")