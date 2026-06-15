"""
===================================================================
TÀI LIỆU THIẾT KẾ LỚP BISTROTABLE
===================================================================
1. Class Attributes (Thuộc tính Lớp):
   - Tên biến: _vat_rate | Ý nghĩa: Tỷ lệ thuế VAT áp dụng chung cho toàn bộ nhà hàng (mặc định 0.08 tức 8%).

2. Instance Attributes (Thuộc tính Đối tượng):
   - Quyền Public: max_capacity | Ý nghĩa: Sức chứa tối đa của bàn ăn (số người tối đa).
   - Quyền Private (Có dấu __): __table_id | Ý nghĩa: Mã định danh duy nhất của bàn (ví dụ: TB01, TB02).
   - Quyền Private (Có dấu __): __current_bill | Ý nghĩa: Tổng số tiền các món ăn đã gọi hiện tại của bàn.

3. Methods (Các Phương thức):
   - Hàm khởi tạo __init__(self, table_id, max_capacity): Khởi tạo mã bàn, sức chứa tối đa. Gán số tiền hóa đơn mặc định ban đầu bằng 0.
   - Getters (Các @property):
     + table_id: Trả về mã bàn để các hàm bên ngoài có thể đọc nhưng không thể sửa trực tiếp.
     + current_bill: Trả về số tiền tạm tính hiện tại của bàn.
     + status: Tính toán động trạng thái bàn ăn (Trả về "Đang trống (Available)" nếu __current_bill == 0, ngược lại trả về "Có khách (Occupied)").
     + total_payment: Tính toán động tổng tiền phải trả sau khi đã cộng thêm thuế VAT dựa trên công thức: __current_bill * (1 + _vat_rate).
   - Instance Methods:
     + order_dish(amount): Cộng thêm tiền món ăn vào __current_bill.
     + cancel_dish(amount): Giảm trừ tiền món ăn khỏi __current_bill, có kiểm tra bẫy không cho giảm quá số tiền hiện tại.
     + checkout(): Reset số tiền __current_bill về 0 để trả lại bàn trống sau khi hoàn tất thanh toán.
   - Class Methods:
     + update_vat_rate(new_rate): Nhận vào tỷ lệ thuế mới và cập nhật trực tiếp vào thuộc tính cấp lớp _vat_rate.
   - Static Methods:
     + validate_table_id(table_id): Kiểm tra định dạng mã bàn (phải bắt đầu bằng chữ "TB" và có độ dài tối thiểu là 3 ký tự).
===================================================================
"""

class BistroTable:
    # Thuộc tính lớp (Class Attribute) để quản lý thuế suất toàn hệ thống
    _vat_rate = 0.08

    def __init__(self, table_id, max_capacity):
        self.__table_id = table_id
        self.max_capacity = max_capacity
        self.__current_bill = 0  # Private attribute áp dụng name mangling

    @property
    def table_id(self):
        return self.__table_id

    @property
    def current_bill(self):
        return self.__current_bill

    # Tính toán động trạng thái bàn ăn dựa trên số tiền hóa đơn hiện tại
    @property
    def status(self):
        if self.__current_bill == 0:
            return "Đang trống (Available)"
        return "Có khách (Occupied)"

    # Tính toán động tổng hóa đơn cuối cùng bao gồm cả thuế VAT
    @property
    def total_payment(self):
        return self.__current_bill * (1 + BistroTable._vat_rate)

    # Chức năng 2: Gọi món mới (Tăng tiền hóa đơn)
    def order_dish(self, amount):
        self.__current_bill += amount
        print(f">> Thanh cong: Da ghi nhan mon an {amount:,}d vao Ban '{self.__table_id}'.")
        print(f">> So tien tam tinh hien tai cua ban: {self.__current_bill:,}d.")

    # Chức năng 3: Hủy món / Giảm trừ hóa đơn
    def cancel_dish(self, amount):
        # Bẫy số 2: Hủy món quá trán
        if amount > self.__current_bill:
            print("Loi: So tien giam tru vuot qua gia tri hoa don hien tai!")
            return

        self.__current_bill -= amount
        print(f">> Thanh cong: Da giam tru {amount:,}d khoi Ban '{self.__table_id}' do su co bep.")
        print(f">> So tien tam tinh con la i: {self.__current_bill:,}d.")
        if self.__current_bill == 0:
            print(f">> Ban '{self.__table_id}' hien da chuyen ve trang thai Dang trong.")

    # Chức năng 5: Reset bàn sau khi thanh toán thành công
    def checkout(self):
        self.__current_bill = 0

    # Chức năng 4: Cập nhật thuế suất VAT toàn nhà hàng
    @classmethod
    def update_vat_rate(cls, new_rate):
        cls._vat_rate = new_rate
        print(f">> Thong bao: Rikkei Bistro cap nhat thue suat VAT moi o muc {int(new_rate * 100)}% thanh cong!")

    # Bẫy số 1: Chuẩn hóa và Validate định dạng mã bàn ăn
    @staticmethod
    def validate_table_id(table_id):
        if table_id.startswith("TB") and len(table_id) >= 3:
            return True
        return False


# Hàm tìm kiếm bàn trong danh sách dựa vào mã bàn đã nhập
def find_table(table_id, table_records):
    # Chuẩn hóa chuỗi chữ thường thành chữ hoa theo yêu cầu (Bẫy số 1)
    cleaned_id = table_id.strip().upper()
    
    if not BistroTable.validate_table_id(cleaned_id):
        print("Loi: Ma ban khong hop le!")
        return None

    for table in table_records:
        if table.table_id == cleaned_id:
            return table

    print(f"Loi: Khong tim thay ma ban '{cleaned_id}' trong he thong!")
    return None


# Hàm kiểm tra đầu vào số tiền là số nguyên dương (Bẫy số 5)
def get_positive_integer(prompt_message):
    try:
        value = int(input(prompt_message))
        if value <= 0:
            print("Loi: Vui long nhap so tien la mot so nguyen duong!")
            return None
        return value
    except ValueError:
        print("Loi: Gia tri nhap vao phai la mot so nguyen!")
        return None


def main():
    # Khởi tạo dữ liệu ban đầu cho hệ thống theo yêu cầu đề bài
    table_records = [
        BistroTable("TB01", 4),
        BistroTable("TB02", 2),
        BistroTable("TB03", 8)
    ]

    while True:
        print("\n===== HE THONG DIEU PHOI BAN AN - RIKKEI BISTRO =====")
        print("1. Hiển thị sơ đồ & Trạng thái bàn ăn")
        print("2. Gọi món mới (Tăng tiền hóa đơn)")
        print("3. Hủy món / Giảm trừ hóa đơn (Sự cố nhà bếp)")
        print("4. Cập nhật thuế suất VAT toàn nhà hàng")
        print("5. Thanh toán hóa đơn & Trả bàn trống")
        print("6. Thoát chương trình")
        print("=====================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- SO DO BAN AN RIKKEI BISTRO ---")
            for idx, table in enumerate(table_records, start=1):
                print(f"{idx}. Mã bàn: {table.table_id} | Sức chứa: {table.max_capacity} người | Tạm tính: {table.current_bill:,}đ | Trạng thái: {table.status}")
            print("----------------------------------")

        elif choice == "2":
            print("\n--- GOI MON MOI ---")
            t_id = input("Nhập mã bàn gọi món: ")
            table = find_table(t_id, table_records)
            if table:
                amount = get_positive_integer("Nhập giá tiền món ăn mới: ")
                if amount is not None:
                    table.order_dish(amount)

        elif choice == "3":
            print("\n--- HUY MON / GIAM TRU HOA DON ---")
            t_id = input("Nhập mã bàn cần hủy món: ")
            table = find_table(t_id, table_records)
            if table:
                amount = get_positive_integer("Nhập giá trị món muốn giảm trừ: ")
                if amount is not None:
                    table.cancel_dish(amount)

        elif choice == "4":
            print("\n--- CAP NHAT THUE SUAT VAT TOAN NHA HANG ---")
            print(f"[HE THONG] Thuế suất VAT hiện tại là: {int(BistroTable._vat_rate * 100)}% ({BistroTable._vat_rate})")
            try:
                new_rate = float(input("Nhập thuế suất VAT mới (ví dụ: 0.1 cho 10%): "))
                # Bẫy số 4: Kiểm tra thuế suất vô lý nằm ngoài khoảng từ 0.0 đến 0.2
                if 0.0 <= new_rate <= 0.2:
                    BistroTable.update_vat_rate(new_rate)
                else:
                    print("Loi: Ty le thue khong hop le! (Phai tu 0.0 den 0.2)")
            except ValueError:
                print("Loi: Ty le thue khong hop le! (Phai nhap vao mot so thuc)")

        elif choice == "5":
            print("\n--- THANH TOAN HOA DON ---")
            t_id = input("Nhập mã bàn thanh toán: ")
            table = find_table(t_id, table_records)
            if table:
                # Bẫy số 3: Nhân viên thực hiện thanh toán trên một bàn đang trống
                if table.current_bill == 0:
                    print("Loi: Ban nay hien dang trong, khong co hoa don de thanh toan!")
                else:
                    print(f"\n--- HOA DON THANH TOAN BAN {table.table_id} ---")
                    print(f"Số tiền món ăn: {table.current_bill:,}đ")
                    print(f"Thuế suất VAT áp dụng: {int(BistroTable._vat_rate * 100)}%")
                    print(f"Tổng tiền cần thanh toán (gồm thuế): {table.total_payment:,}đ")
                    print("-----------------------------------")
                    table.checkout()
                    print(f">> Thanh toan thanh cong! Ban '{table.table_id}' đã được dọn sạch và chuyển sang trạng thái Đang trống.")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống điều phối bàn ăn Rikkei Bistro!")
            break
            
        else:
            print("Loi: Chuc nang khong hop le. Vui long nhap lai tu 1 den 6.")


if __name__ == "__main__":
    main()