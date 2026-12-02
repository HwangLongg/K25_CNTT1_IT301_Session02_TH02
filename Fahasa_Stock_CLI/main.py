from kho_sach import make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock

def show_menu():
    print()
    print('===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====')
    print('1. Xem kho sách')
    print('2. Nhập sách')
    print('3. Bán sách')
    print('4. Top 3 sách tồn nhiều nhất')
    print('5. Thoát')

def show_books(books):
    if not books:
        print('Kho sách đang trống.')
    for i, book in enumerate(books, 1):
        print(f'{i}. {format_book(book)}')
    a, b, c = stock_summary(books)
    print(f'Tổng: {a} đầu sách, {b} cuốn, trị giá {money(c)}')

def receive_menu(books):
    code = input('Mã sách: ').strip().upper()
    try:
        if not code:
            raise ValueError('Mã sách không được để trống')
        book = find_book(books, code)
        if book is not None:
            print(f'Mã đã có: {book[1]} (tồn {book[2]}).')
            qty = input('Số lượng nhập thêm: ')
            print(f'Đã cộng thêm sách. Tồn mới: {add_stock(book, qty)}.')
        else:
            title = input('Tên sách: ')
            price = input('Giá bán (đồng): ')
            qty = input('Số lượng nhập: ')
            add_book(books, code, title, price, qty)
            print(f'Đã thêm sách mới {code}. Kho có {len(books)} đầu sách.')
    except ValueError as error:
        print(f'Lỗi: {error}')

def sell_menu(books):
    code = input('Mã sách: ')
    qty = input('Số lượng bán: ')
    try:
        book = sell_book(books, code, qty)
        print(f'Đã bán. {book[1]} còn {book[2]} cuốn.')
    except ValueError as error:
        print(f'Lỗi: {error}')

def top_menu(books):
    if not books:
        print('Kho sách đang trống.')
        return
    print('Top 3 sách tồn nhiều nhất:')
    for i, book in enumerate(top_stock(books, 3), 1):
        print(f'{i}. {format_book(book)}')

def main():
    books = make_books()
    while True:
        show_menu()
        choice = input('Chọn chức năng (1-5): ').strip()
        if choice == '1':
            show_books(books)
        elif choice == '2':
            receive_menu(books)
        elif choice == '3':
            sell_menu(books)
        elif choice == '4':
            top_menu(books)
        elif choice == '5':
            print('Đã đóng sổ kho. Hẹn gặp lại!')
            break
        else:
            print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.')

if __name__ == '__main__':
    main()
