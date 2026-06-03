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

while True:
    print('\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====')
    print('1. Hiển thị danh sách sản phẩm')
    print('2. Thêm sản phẩm mới')
    print('3. Cập nhật thông tin sản phẩm')
    print('4. Xóa sản phẩm theo mã')
    print('5. Thoát chương trình')
    user_choice = input('Nhập lựa chọn của bạn: ')

    if not user_choice.isdigit():
        print('Bạn không được nhập chữ! Vui lòng nhập lại')
        continue

    match user_choice:

        case "1":
            number_list = 0;

            if len(product_list) == 0:
                print('Danh sách sản phẩm hiện đang trống.')
            else:
                print('danh sách sản phẩm hiện tại:')
                for product in product_list:
                    number_list += 1
                    print(f'{number_list}. Mã SP : {product["product_id"]} | Tên: {product["product_name"]}| Giá: {product["price"]} | Số lượng: {product["quantity"]}')

        case "2":
            check = True
            product_id = input('Nhập mã sản phẩm: ').strip().upper()
            
            for item in product_list:
                if product_id == item["product_id"]:
                    check = False
                    break

            if check:
                product_name = input('Nhập tên sản phẩm: ')
                price = int(input('Nhập giá sản phẩm: '))
                quantity = int(input('Nhập số lượng sản phẩm: '))

                product_list.append({'product_id':product_id , 'product_name':product_name, 'price':price, 'quantity':quantity})
                
                print('Thêm sản phẩm thành công!')
            else:
                print('Mã sản phẩm đã tồn tại!')

        case "3":
            found = True
            choice_id = input('Nhập mã sản phẩm cần cập nhật: ').strip().upper()

            for item in product_list:
                if(item["product_id"]==choice_id):
                    found = False

            if found:
                print('Mã sản phẩm không tồn tại!')
            else:
                update_name = input('Nhập tên sản phẩm mới: ')
                update_price = int(input('Nhập giá tiền mới: '))
                update_quantity = int(input('Nhập số lượng mới: '))

                for value in product_list:
                    if(value["product_id"]==choice_id):
                        value["product_name"] = update_name
                        value["price"] = update_price
                        value["quantity"] = update_quantity
                        print('Cập nhật thông tin sản phẩm thành công!')
                        break
        case "4":
            found = False
            user_choice = input('Nhập mã sản phẩm cần xóa: ').strip().upper()

            for item in product_list:
                if item["product_id"] == user_choice:
                    product_list.remove(item)
                    found = True
                    print('Xóa sản phẩm thành công!')
                    break

            if found:
                print('Không tìm thấy mã sản phẩm cần xoá!')
                break
        case "5":
            print('Thoát chương trình!')
            break


                        
                    



