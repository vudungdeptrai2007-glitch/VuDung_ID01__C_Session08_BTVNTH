while True :

    print("HỆ THỐNG QUẢN LÍ NỘI DUNG TIKTOK")
    print("1. nhập và phân tích thông tin video")
    print("2. chuẩn hóa tên tài khoản")
    print("3. kiểm tra tính hợp lệ của hashtag")
    print("4. tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. thoát chương trình")

    choice = input("chọn chức năng : ")

    match choice :

        case "1" :

            account_name = input("tên tài khoản người đăng video : ")
            title = input("tiêu đề video : ")
            comment = input("mô tả video : ")
            hashtag = input("danh sách hashtag : ")

            if account_name.strip() == "":
                print("tên tài khoản không được rỗng")
                continue

            if comment.strip() == "":
                print("mô tả video không được rỗng")
                continue

            account_name = account_name.strip().title()
            title = title.strip().title()
            comment = comment.strip()
            hashtag = hashtag.split(",")

            print("tên tài khoản :", account_name)
            print("tiêu đề :", title)
            print("mô tả video :", comment)
            print("độ dài mô tả video :", len(comment))
            print("số lượng từ :", len(comment.split()))
            print("danh sách hashtag :", hashtag)
            print("số lượng hashtag :", len(hashtag))
            print("mô tả chữ thường :", comment.lower())
            print("mô tả chữ in hoa :", comment.upper())

        case "2" :

            account = input("nhập tên tài khoản : ")

            if account.strip() == "":
                print("tên tài khoản không được rỗng")

            else:
                print("tên ban đầu :", account)

                account = account.strip().lower()

                if not account.startswith("@"):
                    account = "@" + account

                print("tên chuẩn hóa :", account)

        case "3" :

            hashtag_check = input("nhập hashtag : ")

            if hashtag_check == "":
                print("hashtag không được rỗng")

            elif not hashtag_check.startswith("#"):
                print("hashtag phải bắt đầu bằng #")

            elif len(hashtag_check) < 2:
                print("hashtag phải có ít nhất 2 ký tự")

            elif " " in hashtag_check:
                print("hashtag không được chứa khoảng trắng")

            else:
                valid = True

                for char in hashtag_check[1:]:

                    if not (char.isalnum() or char == "_"):
                        valid = False

                if valid:
                    print("hashtag hợp lệ")
                else:
                    print("hashtag chỉ chứa chữ, số hoặc _")

        case "4" :

            old_word = input("nhập từ khóa cần tìm : ")
            new_word = input("nhập từ khóa thay thế : ")

            if old_word in comment:

                count = comment.count(old_word)

                comment = comment.replace(old_word, new_word)

                print("mô tả mới :", comment)
                print("số lần xuất hiện :", count)

            else:
                print("không tìm thấy từ khóa")

        case "5" :

            print("thoát chương trình")
            break

        case _:
            print("lựa chọn không hợp lệ")
                  
