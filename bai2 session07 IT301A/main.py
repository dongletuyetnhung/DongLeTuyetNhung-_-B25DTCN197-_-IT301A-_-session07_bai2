"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def _parse_group_size(raw_text):
    cleaned = raw_text.strip()
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    if not (cleaned.isdigit() and cleaned.isascii()):
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    count = int(cleaned)
    if not (1 <= count <= 10):
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    return count


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(render(hall))
            free_seats, total_seats = free_count(hall)
            print(f"Còn trống {free_seats}/{total_seats} ghế")
        elif choice == "2":
            raw_seat = input("Ghế (ví dụ C5): ")
            try:
                booked_seat = book(hall, raw_seat)
                print(f"Đã đặt ghế {booked_seat}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            raw_seat = input("Ghế (ví dụ C5): ")
            try:
                canceled_seat = cancel(hall, raw_seat)
                print(f"Đã hủy ghế {canceled_seat}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            raw_people = input("Số người: ")
            try:
                people_count = _parse_group_size(raw_people)
                block = find_block(hall, people_count)
                if block is None:
                    print("Không còn đủ ghế liền nhau")
                else:
                    print(f"Gợi ý: {block[0]} đến {block[1]}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()