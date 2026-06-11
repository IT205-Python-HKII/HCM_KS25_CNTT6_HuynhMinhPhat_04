def menu():
    print("---QUẢN LÝ HÓA ĐƠN---\n" + 
          "1. Hiển thị danh sách hóa đơn\n" + 
          "2. Lập hóa đơn mới tại quầy\n" +
          "3. Cập nhật thông tin hóa đơn\n" +
          "4. Hủy hóa đơn lỗi\n" +
          "5. Tìm kiếm hóa đơn\n" +
          "6. Thống kê phân loại doanh thu\n" +
          "7. Phân loại hóa đơn tự động\n" + 
          "8. Thoát chương trình")

def validate_input(prompt: str, type_input: str = "string"):
    while True:
        user_input = (prompt)
        if not user_input:
            print("Không được để trống!")
            continue
        if type_input == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số lớn hơn 0! Nhập lại")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ! Vui lòng nhập lại!")
        return user_input

def show_bill(bill_list):
    if not bill_list:
        print("Danh sách rỗng!")
    print("---DANH SÁCH HÓA ĐƠN---")
    print(f"{"MÃ HD":<5} | {"Tên sản phẩm":<20} | {"Đơn giá":<15} | {"Số lượng":<10} | {"Giảm giá":<15} | {"Tổng tiền thanh toán":<20} | {"Phân loại giá trị":<20} |")
    for item in bill_list:
        print(f"{item.get('id'):<5} | {item.get('name'):<20} | {item.get('price'):<15} | {item.get('quantity'):<10} | {item.get('voucher'):<15} | {item.get('total_price'):<20} | {item.get('invoice'):<20} |")

def add_bill(bill_list):
    while True:
        bill_id = validate_input("Nhập vào mã HD: ")
        for i in bill_list:
            if i.get("id") == bill_id:
                print("ID bị trùng vui lòng nhập lại")
                break
        else:
            bill_name = validate_input("Nhập vào tên sản phẩm: ")
            bill_price = validate_input("Nhập vào đơn giá: ", "int")
            bill_quantity = validate_input("Nhập vào số lượng: ", "int")
            bill_voucher = validate_input("Nhập vào số tiền giảm giá (nếu có): ", 0)
            # bill_total = (bill_price * bill_quantity - bill_voucher) * 1.1
            new_bill = {
                "id": bill_id,
                "name": bill_name,
                "price": bill_price,
                "quantity": bill_quantity,
                "voucher": bill_voucher,
                # "total_price": bill_total
            }
            bill_list.append(new_bill)
            print("Thêm hóa đơn thành công!")
            break

def update_bill(bill_list):
    if not bill_list:
        print("Danh sách rỗng!")

    up_bill = validate_input("Nhập vào hóa đơn cần cập nhật: ")
    for i in bill_list:
        if up_bill == i.get("id"):
            print("---CẬP NHẬT BILL---")
            bill_price_new = validate_input("Nhập đơn giá cần cập nhật: ", "int")
            bill_quantity_new = validate_input("Nhập vào số lượng cần thay đổi: ", "int")
            bill_voucher_new = validate_input("Nhập vào mã voucher mới: ")
            up_bill_new = {
                "price": bill_price_new,
                "quantity": bill_quantity_new,
                "voucher": bill_voucher_new
            }
            bill_list.append(up_bill_new)
            break
            
def main():
    bill_list = [
        {"id": "HD001", "name": "Bàn phím cơ Corsair", "price": "1800000", "quantity": "2", "voucher": "200000", "total_price": "3740000", "invoice": "Lớn"}
    ]
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                show_bill(bill_list)
            case "2":
                add_bill(bill_list)
            case "3":
                update_bill(bill_list)
            case "4":
                print
            case "5":
                print
            case "6":
                print
            case "7":
                print
            case "8":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ vui lòng chọn lại!")

main()