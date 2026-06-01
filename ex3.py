sender_phone = ""
receiver_phone = ""
delivery_note = ""

while True:
    print("\n" + "=" * 60)
    print("HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS")
    print("=" * 60)
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng")
    print("5. Thoát chương trình")
    print("=" * 60)

    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    # ====================
    # CHỨC NĂNG 1
    # ====================
    if choice == 1:

        sender_name = input("Nhập tên người gửi: ")
        sender_phone_input = input("Nhập SĐT người gửi: ")
        pickup_address = input("Nhập địa chỉ lấy hàng: ")
        receiver_name = input("Nhập tên người nhận: ")
        receiver_phone_input = input("Nhập SĐT người nhận: ")
        delivery_address = input("Nhập địa chỉ giao hàng: ")
        note = input("Nhập ghi chú giao hàng: ")

        if sender_name.strip() == "":
            print("Tên người gửi không được bỏ trống")
            continue

        if sender_phone_input.strip() == "":
            print("Số điện thoại người gửi không được bỏ trống")
            continue

        if pickup_address.strip() == "":
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        if receiver_name.strip() == "":
            print("Tên người nhận không được bỏ trống")
            continue

        if receiver_phone_input.strip() == "":
            print("Số điện thoại người nhận không được bỏ trống")
            continue

        if delivery_address.strip() == "":
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        if note.strip() == "":
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        sender_name = " ".join(sender_name.strip().split()).title()
        receiver_name = " ".join(receiver_name.strip().split()).title()

        pickup_address = " ".join(pickup_address.strip().split())
        delivery_address = " ".join(delivery_address.strip().split())

        note = note.strip()

        sender_phone = sender_phone_input.strip()
        receiver_phone = receiver_phone_input.strip()

        delivery_note = note

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print("Tên người gửi:", sender_name)
        print("Tên người nhận:", receiver_name)

        print("Địa chỉ lấy hàng:", pickup_address)
        print("Địa chỉ giao hàng:", delivery_address)

        print("Ghi chú:", note)

        print("Độ dài ghi chú:", len(note))

        print("Số lượng từ:", len(note.split()))

        print("Ghi chú chữ thường:")
        print(note.lower())

        print("Ghi chú chữ hoa:")
        print(note.upper())

    # ====================
    # CHỨC NĂNG 2
    # ====================
    elif choice == 2:

        order_code = input("Nhập mã đơn hàng: ")

        if order_code.strip() == "":
            print("Mã đơn hàng không được bỏ trống")
            continue

        original_code = order_code

        order_code = order_code.strip().upper()
        order_code = "-".join(order_code.split())

        if not order_code.startswith("GRAB-"):
            order_code = "GRAB-" + order_code

        print("\nMã đơn hàng ban đầu:")
        print(original_code)

        print("\nMã đơn hàng sau chuẩn hóa:")
        print(order_code)

    # ====================
    # CHỨC NĂNG 3
    # ====================
    elif choice == 3:

        if sender_phone == "" or receiver_phone == "":
            print("Chưa có dữ liệu số điện thoại")
            continue

        if not sender_phone.isdigit():
            print("Số điện thoại người gửi không hợp lệ")
            continue

        if len(sender_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        if not receiver_phone.isdigit():
            print("Số điện thoại người nhận không hợp lệ")
            continue

        if len(receiver_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        hidden_sender = sender_phone[:3] + "*****" + sender_phone[-2:]
        hidden_receiver = receiver_phone[:3] + "*****" + receiver_phone[-2:]

        print("SĐT người gửi:", hidden_sender)
        print("SĐT người nhận:", hidden_receiver)

    # ====================
    # CHỨC NĂNG 4
    # ====================
    elif choice == 4:

        if delivery_note == "":
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        find_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")

        total = delivery_note.count(find_keyword)

        if total == 0:
            print("Không tìm thấy từ khóa trong ghi chú giao hàng")

        else:
            new_note = delivery_note.replace(
                find_keyword,
                replace_keyword
            )

            print("Số lần xuất hiện của từ khóa:", total)

            print("\nGhi chú giao hàng sau khi thay thế:")
            print(new_note)

            delivery_note = new_note

    # ====================
    # CHỨC NĂNG 5
    # ====================
    elif choice == 5:
        print("Thoát chương trình")
        break