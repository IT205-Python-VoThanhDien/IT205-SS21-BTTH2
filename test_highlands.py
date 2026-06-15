import unittest
from pos_logic import calculate_total, add_to_order, InvalidQuantityError

class TestHighlandsPOS(unittest.TestCase):
    
    def test_calculate_total(self):
        """Test xem hàm tính tiền có hoạt động chuẩn xác với giỏ hàng giả không"""
        mock_order = [
            {"code": "P1", "name": "Phin Sữa Đá", "price": 35000, "quantity": 2},
            {"code": "F1", "name": "Freeze Trà Xanh", "price": 55000, "quantity": 1}
        ]
        
        # 35000*2 + 55000*1 = 125000
        result = calculate_total(mock_order)
        self.assertEqual(result, 125000)

    def test_invalid_quantity(self):
        """Test xem việc nhập số lượng âm/bằng 0 có ném ra lỗi InvalidQuantityError không"""
        current_order = []
        
        # Bắt buộc hàm add_to_order phải ném ra InvalidQuantityError khi nhập -1
        with self.assertRaises(InvalidQuantityError):
            add_to_order("P1", "-1", current_order)
            
        # Tương tự khi nhập 0
        with self.assertRaises(InvalidQuantityError):
            add_to_order("P1", "0", current_order)

if __name__ == "__main__":
    unittest.main()