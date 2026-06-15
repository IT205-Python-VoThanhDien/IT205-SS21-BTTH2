import logging
from pos_logic import (
    DRINK_MENU, add_to_order, calculate_total, 
    ItemNotFoundError, InvalidQuantityError
)

# Cấu hình Logging hiển thị ra Terminal
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def view_menu():
    """Hiển thị thực đơn"""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, item in DRINK_MENU.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")

def view_cart_and_total(current_order):
    """Hiển thị giỏ hàng và tổng tiền"""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<5} | {'Tên đồ uống':<20} | {'Đơn giá':<8} | {'Số lượng':<8} | {'Thành tiền'}")
    print("-" * 64)
    
    for item in current_order:
        thanh_tien = item["price"] * item["quantity"]
        print(f"{item['code']:<5} | {item['name']:<20} | {item['price']:<8,} | {item['quantity']:<8} | {thanh_tien:,} VNĐ")
    
    print("-" * 64)
    total = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

def main():
    current_order = []
    
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            view_menu()
            
        elif choice == '2':
            print("\n--- THÊM MÓN VÀO GIỎ ---")
            drink_code = input("Nhập mã đồ uống: ")
            quantity_input = input("Nhập số lượng: ")
            
            # Sử dụng try...except để bắt các lỗi ném ra từ add_to_order()
            try:
                add_to_order(drink_code, quantity_input, current_order)
            except (ItemNotFoundError, ValueError, InvalidQuantityError) as e:
                print(e)
                
        elif choice == '3':
            view_cart_and_total(current_order)
            
        elif choice == '4':
            if not current_order:
                print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
                continue
                
            print("\n--- THANH TOÁN ---")
            total = calculate_total(current_order)
            print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")
            
            confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip().lower()
            if confirm == 'y':
                print("Thanh toán thành công.")
                logging.info("Checkout successful")
                current_order.clear() # Làm rỗng giỏ hàng
                print("Giỏ hàng đã được làm trống.")
            elif confirm == 'n':
                print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
            else:
                print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")
                
        elif choice == '5':
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
            
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()