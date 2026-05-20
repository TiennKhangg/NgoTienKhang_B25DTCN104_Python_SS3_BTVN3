for i in range(1,4):
    print("Nhập thông tin nhân viên: ", i)
    id = input("Mã nhân viên (Ví dụ: NV001, DEV009): ")
    name = input("Họ và tên nhân viên")
    room = input("Phòng ban công tác (Ví dụ: IT, Marketing, Kế toán)")

    if id == "" or name == "" or room == "":
        print("[Cảnh báo] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hô sơ nhân viên này")
    else:
        print("Thông tin nhân viên : ", i)
        print("Mã nhân viên : ", id)
        print("Họ và tên nhân viên : ", name)
        print("Phòng ban công tác : ", room)

# hệ thống yêu cầu người dùng nhập thông tin đầu vào nếu nó rỗng -> in ra thông báo, nếu thỏa mãn thì in ra thông tin
# Sử dụng vòng lặp
# Dùng vòng lặp for để lặp đúng 3 lần
# Mỗi lần tương ứng nhập dữ liệu cho 1 nhân viên
# Pseudocode
# Bắt đầu chương trình
# Lặp 3 lần:
#     Nhập mã nhân viên
#     Nhập họ tên
#     Nhập phòng ban
#     Nếu mã nhân viên rỗng
#        HOẶC họ tên rỗng
#        HOẶC chỉ chứa khoảng trắng:    
#         In thông báo lỗi
#     Ngược lại:
#         In Phiếu Hồ sơ Điện tử
# Kết thúc vòng lặp
# In thông báo:
# "Đã hoàn thành nhập hồ sơ cho 3 nhân viên"
# Kết thúc chương trình