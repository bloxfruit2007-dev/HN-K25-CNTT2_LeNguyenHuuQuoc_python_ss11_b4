# dl ban đầu
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

# vòng lặp menu
while True:
    print("HỆ THỐNG VẬN HÀNH CỬA HÀNG")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input('Nhập lựa chon của bạn: ').strip()

    match choice:
        # chức năng 1 ht ds và cảnh báo tồn kho
        case '1': 
            if len(product_list) == 0:
                print("Danh sách sản phẩm đang trống")
            else:
                print("Danh sách sản phẩm hiện tại: ")
                for index, product in enumerate(product_list, start=1):
                    # phân loại tồn hàng kho
                    qty = product["quantity"]
                    if qty == 0:
                        status = "Hết hàng"
                    elif qty <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(f"{index}. Mã SP: {product['product_id']}|"
                        f"Tên: {product['product_name']}|"
                        f"Giá: {product['price']}|"
                        f"Tồn kho: {qty}|"
                        f"Đã bán: {product['sold']}|"
                        f"Trạng thái: {status}")

        # chức năng 2 bán sản phẩm cho khách hàng
        case '2':
            target_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

            # tìm kiếm sản phẩm theo ID
            selected_prd = None
            for product in product_list:
                if product["product_id"] == target_id:
                    selected_product = product
                    break

            if selected_prd is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue

            quantity_str = input("Nhập số lượng khách mua: ").strip()

            # bẫy 3 dl là số âm
            if not quantity_str.isdigit() or int(quantity_str) == 0:
                print("Số lượng mua không hợp lệ")
                continue

            quantity_buy = int(quantity_str)

            # Kiểm tra bẫy vượt biên tồn kho (Bẫy 4)
            if quantity_buy > selected_prd["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue

            # cập nhật trạng thái
            selected_prd["quantity"] -= quantity_buy
            selected_prd["sold"] += quantity_buy
            total_payment = quantity_buy * selected_prd["price"]

            print(f"Bán hàng thành công")

        # cn3 nhập thêm vào kho hàng
        case '3':
            target_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

            # bẫy 2 sp k tồn tại
            selected_prd = None
            for product in product_list:
                if product["product_id"] == target_id:
                    selected_prd = product
                    break

            if selected_prd is None:
                print("Không tìm thấy sản phẩm cần Nhập kho")
                continue

            quantity_str = input("Nhập số lượng nhập thêm: ").strip()

            # ktra dl đầu vào
            if not quantity_str.isdigit() or int(quantity_str) == 0:
                print("Số lượng Nhập kho không hợp lệ")
                continue

            quantity_add = int(quantity_str)

            # Cộng dồn sl
            selected_prd["quantity"] += quantity_add
            print(f"Tồn kho sản phẩm: {selected_prd['quantity']}")

        # cn 4 báo cáo doanh thu
        case '4':
            total_revenue = 0
            max_sold = 0
            best_sellers = [] 

            # ktra có doanh thu chưa
            has_sales = False
            for product in product_list:
                if product["sold"] > 0:
                    has_sales = True
                    break

            if not has_sales:
                print("Chưa có doanh thu phát sinh")
                continue

            for index, product in enumerate(product_list, start=1):
                product_revenue = product["price"] * product["sold"]
                total_revenue += product_revenue

                print(f"{index}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {product_revenue}")

                # tìm sp bán chạy nhất

            print(f"Tổng doanh thu: {total_revenue}")

        # cn thoát
        case '5':
            print("Thoát chương trình.")
            break

        # bãy nhập sai
        case _ :
            print('Lựa chọn không hợp lệ')