"""Chương trình menu dòng lệnh danh sách Xem tiếp FPT Play. Chạy: python main.py"""
from xem_tiep import make_list, watch, finish, next_show


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shows = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            match choice:
                case "1":
                    print(shows.to_text())
                    print(f"Có {shows.count()} chương trình")
                case "2":
                    text = input("Tên chương trình: ")
                    removed = watch(shows, text)
                    current_title = next_show(shows)
                    print(f"Đang xem: {current_title}.")
                    if removed is not None:
                        print(f"Đã bỏ chương trình cũ nhất: {removed}.")
                case "3":
                    current_next = next_show(shows)
                    if current_next is not None:
                        print(f"Tiếp tục xem: {current_next}")
                    else:
                        print("Không có chương trình nào để xem tiếp")
                case "4":
                    text = input("Tên chương trình: ")
                    done = finish(shows, text)
                    print(f"Đã xem xong {done}.")
                case "5":
                    print("Hẹn gặp lại trên FPT Play!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()