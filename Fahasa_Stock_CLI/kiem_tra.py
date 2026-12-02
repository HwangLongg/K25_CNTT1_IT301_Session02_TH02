# Bo kiem tra tai tao theo cac muc cua de
from kho_sach import *
import subprocess
import sys

def raises(message, task):
    try:
        task()
    except ValueError as error:
        assert str(error) == message
        return
    raise AssertionError(message)

def check_summary():
    assert stock_summary(make_books()) == (5, 74, 6867000)
    assert stock_summary([]) == (0, 0, 0)

def check_find():
    assert find_book(make_books(), ' fb003 ')[0] == 'FB003'
    assert find_book(make_books(), 'FB999') is None

def check_add_stock():
    book = make_books()[4]
    assert add_stock(book, '6') == 10
    for bad in ['0', '-2', '2.5', 'abc', '']:
        raises('Số lượng phải là số nguyên dương', lambda: add_stock(book, bad))
    assert book[2] == 10

def check_add_book():
    books = make_books()
    assert add_book(books, ' fb006', 'Hai Số Phận', '135000', '20') == ['FB006', 'Hai Số Phận', 20, 135000]
    for args, msg in [(('', 'A', '1', '1'), 'Mã sách không được để trống'), (('fb001', 'A', '1', '1'), 'Mã sách FB001 đã có trong kho'), (('FB007', ' ', '1', '1'), 'Tên sách không được để trống'), (('FB007', 'A', '-1', '1'), 'Giá bán phải là số nguyên dương'), (('FB007', 'A', '1', '0'), 'Số lượng phải là số nguyên dương')]:
        before = make_books()
        raises(msg, lambda: add_book(before, *args))
        assert before == make_books()

def check_sell():
    books = make_books()
    assert sell_book(books, 'fb002', '3')[2] == 22
    raises('Mã sách FB999 không có trong kho', lambda: sell_book(books, 'fb999', '1'))
    raises('Không đủ sách: còn 12 cuốn', lambda: sell_book(books, 'FB001', '13'))
    raises('Số lượng phải là số nguyên dương', lambda: sell_book(books, 'FB001', '0'))
    assert books[0][2] == 12
    assert sell_book(books, 'FB005', '4')[2] == 0

def check_top():
    books = make_books()
    assert [b[0] for b in top_stock(books, 3)] == ['FB002', 'FB004', 'FB001']
    assert books == make_books()
    assert len(top_stock(books[:2], 3)) == 2 and top_stock([], 3) == []

def check_cli():
    keys = ['4','2','fb005','6','2','FB006','Hai Số Phận','135000','20','3','FB002','3','3','FB999','1','3','FB001','13','3','FB001','0','2','FB007','','99000','5','2','FB007','Rừng Na Uy','-99000','5','x','1','5']
    out = subprocess.run([sys.executable,'main.py'], input='\n'.join(keys)+'\n', capture_output=True, text=True, timeout=10, check=True).stdout
    pos = 0
    for line in ['Top 3 sách tồn nhiều nhất:', '1. FB002 | Nhà Giả Kim | tồn 25 | 79.000đ', '3. FB001 | Đắc Nhân Tâm | tồn 12 | 86.000đ', 'Mã đã có: Mắt Biếc (tồn 4).', 'Đã cộng thêm sách. Tồn mới: 10.', 'Đã thêm sách mới FB006. Kho có 6 đầu sách.', 'Đã bán. Nhà Giả Kim còn 22 cuốn.', 'Lỗi: Mã sách FB999 không có trong kho', 'Lỗi: Không đủ sách: còn 12 cuốn', 'Lỗi: Số lượng phải là số nguyên dương', 'Lỗi: Tên sách không được để trống', 'Lỗi: Giá bán phải là số nguyên dương', 'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.', 'Tổng: 6 đầu sách, 97 cuốn, trị giá 9.990.000đ', 'Đã đóng sổ kho. Hẹn gặp lại!']:
        pos = out.index(line, pos) + len(line)

if __name__ == '__main__':
    checks = [check_summary, check_find, check_add_stock, check_add_book, check_sell, check_top, check_cli]
    passed = 0
    for check in checks:
        try:
            check()
            passed += 1
            print('ĐẠT |', check.__name__)
        except Exception as error:
            print('CHƯA ĐẠT |', check.__name__, error)
    print(f'Kết quả: {passed}/7 mục đạt')
