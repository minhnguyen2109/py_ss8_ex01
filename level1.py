video_description = ""
hashtags = ""

while True:
    print("\n=+= HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK =+=\n")
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")

    chon = input("Mời bạn chọn chức năng (1-5): ")

    if not chon.isdigit():
        print("\n[LỖI] Lựa chọn không hợp lệ\n")
        continue

    chon = int(chon)

    if chon == 1:
        username = input("Nhập tên tài khoản: ")
        video_title = input("Nhập tiêu đề video: ")
        mo_ta_nhap = input("Nhập mô tả video: ")
        hashtags_nhap = input("Nhập hashtag cách nhau bởi dấu phẩy: ")

        if not username.strip():
            print("\nTên tài khoản không được rỗng\n")
            continue
        if not mo_ta_nhap.strip():
            print("\nMô tả video không được rỗng\n")
            continue

        ten_chuan = username.strip()
        tieu_de_chuan = video_title.strip().title()
        mo_ta_chuan = mo_ta_nhap.strip()
        hashtags = hashtags_nhap.strip()
        video_description = mo_ta_chuan

        do_dai = len(mo_ta_chuan)
        so_tu = len(mo_ta_chuan.split())
        hashtag_chuan = hashtags.replace(" ", "")
        so_luong_hashtag = hashtag_chuan.count(",") + 1
        mo_ta_thuong = mo_ta_chuan.lower()
        mo_ta_hoa = mo_ta_chuan.upper()

        print("\n===== BÁO CÁO THỐNG KÊ =====\n")
        print("Tên tài khoản:", ten_chuan)
        print("Tiêu đề video:", tieu_de_chuan)
        print("Mô tả video:", mo_ta_chuan)
        print("Độ dài mô tả:", do_dai)
        print("Số lượng từ:", so_tu)
        print("Danh sách hashtag:", hashtag_chuan)
        print("Số lượng hashtag:", so_luong_hashtag)
        print("Mô tả chữ thường:", mo_ta_thuong)
        print("Mô tả chữ hoa:", mo_ta_hoa)

    elif chon == 2:
        ten_tho = input("Nhập tên tài khoản TikTok: ")
        if not ten_tho.strip():
            print("\nTên tài khoản không được rỗng\n")
            continue
        ten_chuan = "@" + ten_tho.strip().lower()
        print("Tên tài khoản ban đầu:", ten_tho)
        print("Tên tài khoản chuẩn hóa:", ten_chuan)

    elif chon == 3:
        hashtag = input("Nhập hashtag: ")
        if not hashtag:
            print("\nHashtag không được rỗng\n")
        elif not hashtag.startswith("#"):
            print("\nHashtag phải bắt đầu bằng #\n")
        elif " " in hashtag:
            print("\nHashtag không được chứa khoảng trắng\n")
        elif len(hashtag) < 2:
            print("\nHashtag phải có ít nhất 2 ký tự\n")
        elif not hashtag[1:].replace("_", "").isalnum():
            print("\nHashtag chứa ký tự không hợp lệ\n")
        else:
            print("\nHashtag hợp lệ\n")
            hashtags = hashtags + "," + hashtag
            print("Danh sách hashtag hiện tại:")
            print(hashtags)

    elif chon == 4:
        if not video_description:
            print("\nChưa có mô tả video\n")
            continue
        tu_cu = input("Nhập từ khóa cần tìm: ")
        tu_moi = input("Nhập từ khóa thay thế: ")
        if tu_cu in video_description:
            so_lan = video_description.count(tu_cu)
            mo_ta_moi = video_description.replace(tu_cu, tu_moi)
            print("Số lần xuất hiện:", so_lan)
            print("\nMô tả sau khi thay thế:\n")
            print(mo_ta_moi)
        else:
            print("\nKhông tìm thấy từ khóa\n")

    elif chon == 5:
        print("\nThoát chương trình\n")
        break

    else:
        print("\n[LỖI] Vui lòng chọn từ 1 đến 5\n")