import logging

# 1. Khởi tạo dữ liệu thực đơn
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

# 2. Định nghĩa Custom Exceptions (Các lỗi tự tạo)
class ItemNotFoundError(Exception):
    """Lỗi văng ra khi mã đồ uống không tồn tại trong DRINK_MENU"""
    pass

class InvalidQuantityError(Exception):
    """Lỗi văng ra khi số lượng nhập vào <= 0"""
    pass

# 3. Các hàm xử lý logic
def add_to_order(drink_code, quantity_input, current_order):
    """
    Hàm xử lý thêm món vào giỏ hàng.
    Kiểm tra mã hợp lệ, số lượng hợp lệ và đưa vào list current_order.
    """
    # Xử lý khoảng trắng và in hoa mã đồ uống (Ví dụ: '  f1 ' -> 'F1')
    drink_code = drink_code.strip().upper()
    
    # Bẫy 2: Mã đồ uống không tồn tại
    if drink_code not in DRINK_MENU:
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        raise ItemNotFoundError("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")

    # Bẫy 1: Số lượng không phải là số nguyên (nhập chữ cái, khoảng trắng...)
    try:
        quantity = int(quantity_input)
    except ValueError:
        logging.error("ValueError - Invalid quantity input")
        raise ValueError("Vui lòng nhập số lượng là một số nguyên!")

    # Bẫy 3: Số lượng âm hoặc bằng 0
    if quantity <= 0:
        logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise InvalidQuantityError("Số lượng phải lớn hơn 0!")

    # Nếu qua hết các bẫy lỗi, tiến hành thêm món
    item_info = DRINK_MENU[drink_code]
    current_order.append({
        "code": drink_code,
        "name": item_info["name"],
        "price": item_info["price"],
        "quantity": quantity
    })
    
    logging.info(f"Added {quantity} of {drink_code} to order")
    print(f"Đã thêm {quantity} x {item_info['name']} vào giỏ hàng.")

def calculate_total(current_order):
    """Hàm tính tổng tiền của toàn bộ giỏ hàng."""
    total = 0
    for item in current_order:
        total += item["price"] * item["quantity"]
    return total