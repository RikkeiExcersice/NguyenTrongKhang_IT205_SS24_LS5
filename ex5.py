# THIẾT KẾ LỚP (CLASS DESIGN DOCUMENT)
# Class: MenuItem
# 1. Class Attributes
# ----------------------------------------------------------
# service_charge:
#     - Thuộc tính lớp dùng chung cho toàn hệ thống.
#     - Lưu mức phụ phí dịch vụ hiện tại.
#     - Ví dụ: 0.0 (0%), 0.1 (10%).
#
#
# 2. Instance Attributes
# ----------------------------------------------------------
# Public:
#     - item_id      : Mã món
#     - item_name    : Tên món
#
# Private (Encapsulation):
#     - __base_price     : Giá gốc
#     - __is_available   : Trạng thái kinh doanh
#
#
# 3. Methods
# ----------------------------------------------------------
# __init__(self, item_id, item_name, base_price)
#     - Khởi tạo mã món, tên món, giá gốc.
#     - Trạng thái mặc định: Đang bán (True).
#
#
# @property base_price
#     - Đọc giá gốc.
#
# @base_price.setter
#     - Kiểm tra giá > 0.
#     - Nếu không hợp lệ:
#           + In thông báo lỗi.
#           + Giữ nguyên giá cũ.
#
#
# @property is_available
#     - Đọc trạng thái bán.
#
#
# Instance Methods
# ----------------------------------------------------------
# toggle_availability(self)
#     - Đảo trạng thái bán.
#
# calculate_selling_price(self)
#     - Tính giá niêm yết:
#       giá gốc + giá gốc * service_charge
#
#
# @classmethod
# ----------------------------------------------------------
# update_service_charge(cls, new_rate)
#     - Cập nhật phụ phí dịch vụ cho toàn hệ thống.
#
#
# @staticmethod
# ----------------------------------------------------------
# is_valid_item_id(item_code)
#     - Kiểm tra mã món:
#       + 2 chữ cái in hoa
#       + 2 chữ số
#     - Ví dụ hợp lệ:
#       CF01, TE02, JU99
#
import re


class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True

    # Getter / Setter

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        if new_price <= 0:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")
            return

        self.__base_price = new_price

    @property
    def is_available(self):
        return self.__is_available

    # Instance Methods

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):
        return int(
            self.__base_price
            + (self.__base_price * MenuItem.service_charge)
        )

    # Class Method

    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate

    # Static Method

    @staticmethod
    def is_valid_item_id(item_code):
        return bool(re.fullmatch(r"[A-Z]{2}\d{2}", item_code))

# MOCK DATA
menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]

# HÀM HỖ TRỢ
def find_item_by_id(item_id):
    for item in menu_db:
        if item.item_id == item_id:
            return item
    return None

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình")
    print("======================================================")

    choice = input("Chọn chức năng (1-6): ").strip()

    match choice:
        case "1":

            print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")

            for index, item in enumerate(menu_db, start=1):

                status = (
                    "Đang bán"
                    if item.is_available
                    else "Hết hàng"
                )

                print(
                    f"{index}. "
                    f"Mã: {item.item_id} | "
                    f"Tên: {item.item_name} | "
                    f"Trạng thái: {status} | "
                    f"Giá niêm yết: "
                    f"{item.calculate_selling_price():,} VNĐ"
                )
        case "2":

            print("\n--- THÊM MÓN MỚI VÀO MENU ---")

            item_id = input("Nhập mã món: ").strip()

            if not MenuItem.is_valid_item_id(item_id):
                print("\nMã món không hợp lệ!")
                print(
                    "Mã món phải gồm 2 chữ cái in hoa "
                    "và 2 chữ số. Ví dụ: CF01."
                )
                continue

            if find_item_by_id(item_id):
                print("Mã món đã tồn tại trong hệ thống!")
                continue

            item_name = input("Nhập tên món: ").strip()

            try:
                base_price = int(input("Nhập giá gốc: "))

                if base_price <= 0:
                    print("Giá đồ uống phải lớn hơn 0!")
                    continue

            except ValueError:
                print("Giá không hợp lệ!")
                continue

            menu_db.append(
                MenuItem(
                    item_id,
                    item_name.title(),
                    base_price
                )
            )

            print("\nThêm món mới thành công!")
        case "3":

            print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")

            item_id = input(
                "Nhập mã món cần cập nhật: "
            ).strip()

            item = find_item_by_id(item_id)

            if not item:
                print("Không tìm thấy món có mã này!")
                continue

            item.toggle_availability()

            status = (
                "ĐANG BÁN"
                if item.is_available
                else "HẾT HÀNG"
            )

            print(
                f">> Đã cập nhật "
                f"{item.item_name} thành {status}!"
            )
        case "4":

            print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")

            item_id = input("Nhập mã món cần đổi giá: ").strip()

            item = find_item_by_id(item_id)

            if not item:
                print("Không tìm thấy món có mã này!")
                continue

            try:
                new_price = int(input("Nhập giá tiền mới: "))

            except ValueError:
                print("Giá không hợp lệ!")
                continue

            old_price = item.base_price

            item.base_price = new_price

            if item.base_price != old_price:
                print("Cập nhật giá gốc thành công!")
        # 5.
        case "5":

            print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ ""TOÀN HỆ THỐNG ---")

            print(
                f"Phụ phí hiện tại: "
                f"{MenuItem.service_charge * 100:.0f}%"
            )

            try:
                new_rate = float(
                    input("Nhập phụ phí mới ""(VD: 0.1 = 10%): ")
                )

                if new_rate < 0:
                    print("Phụ phí không hợp lệ!")
                    continue

            except ValueError:
                print("Phụ phí không hợp lệ!")
                continue

            MenuItem.update_service_charge(new_rate)

            print(
                "Cập nhật phụ phí dịch vụ thành công!"
            )
        # 6.
        case "6":

            print("\nCảm ơn bạn đã sử dụng ""hệ thống Rikkei Coffee!")

            break
        case _:
            print("Vui lòng chọn từ 1 đến 6!")