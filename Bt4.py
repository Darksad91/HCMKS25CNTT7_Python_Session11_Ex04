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

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Vui lòng chọn chức năng (1-5): ")

    match choice:
        case "1":
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
                continue

            print("\nDanh sách sản phẩm hiện tại:")

            for i, product in enumerate(product_list, start=1):
                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

        case "2":
            product_id = input(
                "Nhập mã sản phẩm khách muốn mua: "
            ).strip().upper().replace(" ", "")

            if not any(product["product_id"] == product_id for product in product_list):
                print("Không tìm thấy sản phẩm cần bán.")
                continue

            quantity_buy = input("Nhập số lượng khách mua: ")

            try:
                quantity_buy = int(quantity_buy)

                if quantity_buy <= 0:
                    print("Số lượng mua không hợp lệ.")
                    continue

            except ValueError:
                print("Số lượng mua không hợp lệ.")
                continue

            for product in product_list:
                if product["product_id"] == product_id:

                    if quantity_buy > product["quantity"]:
                        print("Số lượng trong kho không đủ để bán.")
                        break

                    product["quantity"] -= quantity_buy
                    product["sold"] += quantity_buy

                    total_price = quantity_buy * product["price"]

                    print("Bán sản phẩm thành công.")
                    print(f"Khách cần thanh toán: {total_price} VNĐ")
                    break

        case "3":
            product_id = input(
                "Nhập mã sản phẩm cần nhập thêm: "
            ).strip().upper().replace(" ", "")

            if not any(product["product_id"] == product_id for product in product_list):
                print("Không tìm thấy sản phẩm cần nhập kho.")
                continue

            quantity_import = input("Nhập số lượng nhập thêm: ")

            try:
                quantity_import = int(quantity_import)

                if quantity_import <= 0:
                    print("Số lượng nhập kho không hợp lệ.")
                    continue

            except ValueError:
                print("Số lượng nhập kho không hợp lệ.")
                continue

            for product in product_list:
                if product["product_id"] == product_id:
                    product["quantity"] += quantity_import
                    print("Nhập kho thành công.")
                    break

        case "4":
            total_revenue = 0
            total_sold = sum(product["sold"] for product in product_list)

            if total_sold == 0:
                print("Chưa có doanh thu phát sinh.")
                continue

            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

            for i, product in enumerate(product_list, start=1):
                revenue = product["price"] * product["sold"]
                total_revenue += revenue

                print(
                    f"{i}. {product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                )

            best_seller = max(
                product_list,
                key=lambda product: product["sold"]
            )

            print(f"\nTổng doanh thu: {total_revenue}")
            print(
                f"Sản phẩm bán chạy nhất: "
                f"{best_seller['product_name']}"
            )

        case "5":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")