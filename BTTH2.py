saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

option = ''

while option != '7':
    print('=== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====')
    print('1. Xem danh sách sổ tiết kiệm')
    print('2. Mở sổ tiết kiệm mới')
    print('3. Cập nhật thông tin sổ tiết kiệm')
    print('4. Tất toán hoặc xóa sổ tiết kiệm')
    print('5. Tính lãi dự kiến đến khi hết hạn')
    print('6. Kiểm tra điều kiện rút trước hạn')
    print('7. Thoát chương trình')

    option = input('Nhập vào lựa chọn của bạn(1-7): ')

    match option:
        case '1':
            print()
            if saving_accounts == []:
                print('Danh sách sổ tiết kiệm hiện đang trống')
            else:
                print('Danh sách sổ tiết kiệm:')
                for i, item in enumerate(saving_accounts, start = 1):
                    print(f'{i}. Mã số: {item["account_id"]} | Khách hàng: {item["customer_name"]} | Số tiền gửi: {item["balance"]} | Kỳ hạn: {item['term_months']} tháng | Lãi suất: {item['interest_rate']}%/năm | Trạng thái: {item['status']}')

            print()
        case "2":
            print()
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()

            existed = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    existed = True
                    break

            if existed:
                print("Mã sổ tiết kiệm đã tồn tại!")

            else:
                customer_name = input("Nhập tên khách hàng: ").strip()

                if customer_name == "":
                    print("Tên khách hàng không được để trống")

                else:
                    balance = input("Nhập số tiền gửi: ")
                    term_months = input("Nhập kỳ hạn gửi theo tháng: ")
                    interest_rate = input("Nhập lãi suất năm: ")

                    if not balance.isdigit() or not term_months.isdigit():
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                    elif int(balance) <= 0 or int(term_months) <= 0:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                    elif not interest_rate.replace(".", "", 1).isdigit():
                        print("Lãi suất không hợp lệ!")

                    elif float(interest_rate) <= 0:
                        print("Lãi suất không hợp lệ!")

                    else:
                        saving_accounts.append({
                            "account_id": account_id,
                            "customer_name": customer_name,
                            "balance": int(balance),
                            "term_months": int(term_months),
                            "interest_rate": float(interest_rate),
                            "status": "active"
                        })

                        print("Mở sổ tiết kiệm thành công!")
            print()
        case "3":
            print()
            input_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

            check = False

            for account in saving_accounts:
                if account["account_id"] == input_id:

                    check = True

                    if account["status"] == "closed":
                        print("Không thể cập nhật sổ tiết kiệm đã tất toán")

                    else:
                        customer_name = input("Nhập tên khách hàng mới: ").strip()
                        balance = input("Nhập số tiền gửi mới: ")
                        term_months = input("Nhập kỳ hạn mới: ")
                        interest_rate = input("Nhập lãi suất năm mới: ")

                        if customer_name == "":
                            print("Tên khách hàng không được để trống")

                        elif not balance.isdigit() or not term_months.isdigit():
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                        elif int(balance) <= 0 or int(term_months) <= 0:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                        elif not interest_rate.replace(".", "", 1).isdigit():
                            print("Lãi suất không hợp lệ!")

                        elif float(interest_rate) <= 0:
                            print("Lãi suất không hợp lệ!")

                        else:
                            account["customer_name"] = customer_name
                            account["balance"] = int(balance)
                            account["term_months"] = int(term_months)
                            account["interest_rate"] = float(interest_rate)

                            print("Cập nhật thành công!")

                    break

            if not check:
                print("Không tìm thấy mã sổ tiết kiệm")
            print()
        case "4":
            print()
            input_id = input("Nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()

            check = False

            for account in saving_accounts:
                if account["account_id"] == input_id:
                    check = True
                    account["status"] = "closed"
                    print("Tất toán thành công!")
                    break

            if not check:
                print("Không tìm thấy mã sổ tiết kiệm")
            print()
        case "5":
            print()
            input_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()

            check = False

            for account in saving_accounts:
                if account["account_id"] == input_id:
                    check = True

                    if account["status"] == "active":
                        interest = account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12
                        total_amount = account["balance"] + interest

                        print(f"Tiền lãi: {interest}")
                        print(f"Tổng tiền nhận: {total_amount}")

                    else:
                        print("Sổ ngừng hoạt động")

                    break

            if not check:
                print("Không tìm thấy sổ tiết kiệm")
            print()
        case "6":
            print()
            input_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

            check = False

            for account in saving_accounts:
                if account["account_id"] == input_id:

                    check = True

                    if account["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")

                    else:
                        actual_months = input("Nhập số tháng thực gửi: ")

                        if not actual_months.isdigit():
                            print("Số tháng thực gửi không hợp lệ!")

                        elif int(actual_months) <= 0:
                            print("Số tháng thực gửi không hợp lệ!")

                        else:
                            actual_months = int(actual_months)

                            if actual_months < account["term_months"]:
                                rate = 0.5
                                print("Khách hàng rút trước hạn")
                            else:
                                rate = account["interest_rate"]
                                print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

                            interest = account["balance"] * rate / 100 * actual_months / 12
                            total_amount = account["balance"] + interest

                            print(f"Tiền lãi thực nhận: {interest}")
                            print(f"Tổng tiền thực nhận: {total_amount}")

                    break

            if not check:
                print("Không tìm thấy mã sổ tiết kiệm")
            print()
        case "7":
            print("Thoát chương trình")

        case _:
            print("Lỗi. Vui lòng nhập đúng lựa chọn")


