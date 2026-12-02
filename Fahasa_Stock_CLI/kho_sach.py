SAMPLE_BOOKS = [
    ['FB001', 'Đắc Nhân Tâm', 12, 86000],
    ['FB002', 'Nhà Giả Kim', 25, 79000],
    ['FB003', 'Tuổi Trẻ Đáng Giá Bao Nhiêu', 8, 90000],
    ['FB004', 'Cây Cam Ngọt Của Tôi', 25, 108000],
    ['FB005', 'Mắt Biếc', 4, 110000],
]

def make_books():
    return [book[:] for book in SAMPLE_BOOKS]

def money(amount):
    return f"{amount:,}".replace(',', '.') + 'đ'

def format_book(book):
    return f'{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}'

def parse_positive(text, message):
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)

# Tinh tong kho
def stock_summary(books):
    qty = value = 0
    for book in books:
        qty += book[2]
        value += book[2] * book[3]
    return len(books), qty, value

def find_book(books, code):
    code = code.strip().upper()
    for book in books:
        if book[0] == code:
            return book
    return None

def add_stock(book, qty_text):
    qty = parse_positive(qty_text, 'Số lượng phải là số nguyên dương')
    book[2] += qty
    return book[2]

def add_book(books, code, title, price_text, qty_text):
    code = code.strip().upper()
    title = title.strip()
    if not code:
        raise ValueError('Mã sách không được để trống')
    if find_book(books, code) is not None:
        raise ValueError(f'Mã sách {code} đã có trong kho')
    if not title:
        raise ValueError('Tên sách không được để trống')
    price = parse_positive(price_text, 'Giá bán phải là số nguyên dương')
    qty = parse_positive(qty_text, 'Số lượng phải là số nguyên dương')
    book = [code, title, qty, price]
    books.append(book)
    return book

def sell_book(books, code, qty_text):
    code = code.strip().upper()
    book = find_book(books, code)
    if book is None:
        raise ValueError(f'Mã sách {code} không có trong kho')
    qty = parse_positive(qty_text, 'Số lượng phải là số nguyên dương')
    if qty > book[2]:
        raise ValueError(f'Không đủ sách: còn {book[2]} cuốn')
    book[2] -= qty
    return book

# Sap xep ban sao, khong doi kho goc
def top_stock(books, k):
    return sorted(books, key=lambda book: book[2], reverse=True)[:k]
