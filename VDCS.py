# danh sách ban đầu 
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

# vòng lặp hệ thống
while True:
    # menu
    print("HỆ THỐNG QUẢN LÝ SẢN PHẨM")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input('Nhập lựa chọn của bạn: ').strip()

    # lựa chọn
    match choice:
        # hiển thị danh sách sản phẩm
        case '1':
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    print(f"{index}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Số lượng: {product['quantity']}")

        # chức năng 2 thếm sản phẩm mới
        case '2':
            # nhập dl đầu vào
            raw_id = input("Nhập mã sản phẩm: ")

            #chuẩn hóa dl
            product_id = raw_id.strip().upper()

            # kiểm trá trùng
            is_duplicate = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Mã sản phẩm bị trùng")
                continue
                # quay lại menu chính

            product_name = input("- Nhập tên sản phẩm: ").strip()
            price_str = input("- Nhập giá sản phẩm: ").strip()
            quantity_str = input("- Nhập số lượng sản phẩm: ").strip()

            # bãy 4 ktra số âm
            if not (price_str.isdigit() and quantity_str.isdigit()):
                print("Giá không hợp lệ")
                continue

            # ép kiểu
            price = int(price_str)
            quantity = int(quantity_str)

            if price <= 0 or quantity <= 0:
                print("Số lượng không hợp lệ")
                continue

            # thêm sp mơi vào ds
            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }

            product_list.append(new_product)
            print("Thêm sản phẩm thành công")


        # chức năng 3 cập nhật tt sản phẩm
        case '3':
            target_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

            # Tìm kiếm sp trong ds
            found_product = None
            for product in product_list:
                if product["product_id"] == target_id:
                    found_product = product
                    break

            if found_product is not None:
                new_name = input(f"Nhập tên mới: ").strip()
                new_price_str = input(f"Nhập giá mới: ").strip()
                new_quantity_str = input(f"Nhập số lượng mới: ").strip()

                # kiểm tra rằng buộc bẫy 4
                if not (new_price_str.isdigit() and new_quantity_str.isdigit()):
                    print("Lỗi")
                    continue

                new_price = int(new_price_str)
                new_quantity = int(new_quantity_str)

                if new_price <= 0 or new_quantity <= 0:
                    print("Lỗi")
                    continue

                # ghi đè dl
                found_product["product_name"] = new_name
                found_product["price"] = new_price
                found_product["quantity"] = new_quantity
                print("Cập nhật thông tin sản phẩm thành công")
            else:
                # tb k tìm thấy mã bẫy 3
                print("Không tìm thấy mã sản phẩm cần cập nhật")

        # chức nằng 4 xóa sp
        case '4':
            target_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

            # tìm vị trí
            target_index = -1
            for i in range(len(product_list)):
                if product_list[i]["product_id"] == target_id:
                    target_index = i
                    break

            if target_index != -1:
                # xóa khi tìm thấy
                product_list.pop(target_index)
                print("Xóa sản phẩm thành công")
            else:
                # thông báo khi k tìm thấy
                print("Không tìm thấy mã sản phẩm cần xoá")

        # chức măg 5 
        case '5':
            print("Thoát chương trình")
            break 

        # bẫy nhập khác 12345
        case _ :
            print('Lựa chọn không hợp lệ')