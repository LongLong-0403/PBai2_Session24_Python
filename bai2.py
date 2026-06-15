"""
1. Nếu để thuộc tính points tự do (public), hậu quả đối với cơ sở dữ liệu và các phép toán cộng trừ điểm sau này là gì?
=> Dữ liệu có thể bị gán sai giá trị như số âm hoặc chuỗi.
=> Làm sai lệch dữ liệu khách hàng.
=> Các phép toán cộng/trừ điểm có thể báo lỗi TypeError hoặc cho kết quả không chính xác.

2. Khi ta che giấu points thành __points, người dùng không thể gán giá trị được nữa.
Để tạo ra một "bộ lọc" kiểm tra dữ liệu trước khi cho phép gán giá trị mới vào __points,
ta cần sử dụng Decorator nào?
=> @property kết hợp với @points.setter.

3. Quan sát hàm is_eligible_for_voucher.
Tại sao việc truyền tham số self vào hàm này lại bị coi là dư thừa và thiết kế tồi?
=> Vì hàm không sử dụng bất kỳ thuộc tính nào của object.
=> Hàm chỉ kiểm tra bill_amount có lớn hơn hoặc bằng 200000 hay không.
=> Do đó không cần self.

4. Để hàm is_eligible_for_voucher hoạt động như một hàm tiện ích độc lập bên trong Class,
ta cần dùng Decorator nào?
=> @staticmethod.

Sự khác biệt giữa @staticmethod và @classmethod là gì?
=> @staticmethod:
   - Không nhận self.
   - Không nhận cls.
   - Không truy cập được thuộc tính của object hoặc class.
   - Chỉ là hàm tiện ích đặt bên trong class.

=> @classmethod:
   - Nhận cls.
   - Truy cập và thay đổi được Class Attribute.
   - Thường dùng để thao tác dữ liệu chung của toàn bộ class.
"""
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng không hợp lệ!")

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# ===== KIỂM CHỨNG HỆ THỐNG =====

card1 = MemberCard("Le Van C", 100)

# Thử gán dữ liệu sai
card1.points = -50
# card1.points = "một trăm"

# Kiểm tra voucher trực tiếp từ Class
result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250000 VNĐ có được tặng Voucher không? {result}")