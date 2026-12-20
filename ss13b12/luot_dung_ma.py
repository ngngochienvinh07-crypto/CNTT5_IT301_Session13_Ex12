"""Sổ lượt dùng mã khuyến mãi Xanh SM: mỗi mã có số lượt tối đa, mỗi khách chỉ dùng một mã một lần."""


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, chữ in hoa."""
    return text.strip().upper()


class PromoBook:
    def __init__(self):
        self.codes = {}
        self.used = set()

    def add_code(self, code, max_uses):
        """Thêm mã đã chuẩn hóa với số lượt tối đa."""
        normalized_code = normalize(code)
        if type(max_uses) is not int or max_uses <= 0:
            return f"Số lượt không hợp lệ: {max_uses}"
        if normalized_code in self.codes:
            return f"Mã đã tồn tại: {normalized_code}"
        self.codes[normalized_code] = max_uses
        return f"Đã thêm mã {normalized_code} ({max_uses} lượt)"

    def use(self, customer, code):
        """Áp dụng mã nếu mã còn lượt và khách chưa dùng mã đó."""
        normalized_customer = normalize(customer)
        normalized_code = normalize(code)
        if normalized_code not in self.codes:
            return f"Mã không tồn tại: {normalized_code}"
        key = (normalized_customer, normalized_code)
        if key in self.used:
            return f"{normalized_customer} đã dùng mã {normalized_code}"
        if self.codes[normalized_code] <= 0:
            return f"Mã {normalized_code} đã hết lượt"
        self.used.add(key)
        self.codes[normalized_code] -= 1
        return f"Áp dụng {normalized_code} cho {normalized_customer} (còn {self.codes[normalized_code]} lượt)"

    def remaining(self, code):
        """Trả số lượt còn hoặc âm một nếu mã chưa tồn tại."""
        return self.codes.get(normalize(code), -1)


if __name__ == "__main__":
    book = PromoBook()
    print(book.add_code("XANH50", 2))
    print(book.add_code("xanh50 ", 5))
    print(book.add_code("SANBAY", 0))
    print(book.use("KH001", "XANH50"))
    print(book.use("kh001", " xanh50"))
    print(book.use("KH002", "XANH50"))
    print(book.use("KH003", "XANH50"))
    print(book.use("KH003", "TET2026"))
    print("Còn lại:", book.remaining("XANH50"), book.remaining("TET2026"))
