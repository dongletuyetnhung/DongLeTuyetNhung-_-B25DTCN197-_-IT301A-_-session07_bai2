import os
import subprocess
import sys

from ghe_cgv import (
    book,
    cancel,
    find_block,
    free_count,
    make_hall,
    make_sample_hall,
    parse_seat,
)

def _assert_value_error(expected_msg, fn):
    try:
        fn()
    except ValueError as err:
        assert str(err) == expected_msg, f"Mong đợi '{expected_msg}', nhận '{err}'"
        return
    raise AssertionError(f"Chưa báo ValueError('{expected_msg}')")


def run_tests():
   
    hall_3x4 = make_hall(3, 4)
    assert len(hall_3x4) == 3 and len(hall_3x4[0]) == 4
    assert hall_3x4[0] is not hall_3x4[1]
    hall_3x4[0][0] = "X"
    assert hall_3x4[1][0] == "."

    for bad_rows, bad_cols in [(0, 5), (27, 5), (5, 0), (5, 31), (2.0, 5), ("5", 5)]:
        _assert_value_error("Kích thước phòng không hợp lệ", lambda r=bad_rows, c=bad_cols: make_hall(r, c))

   
    base_hall = make_hall(5, 10)
    assert parse_seat(base_hall, " c5 ") == (2, 4)
    assert parse_seat(base_hall, "A10") == (0, 9)
    assert parse_seat(base_hall, "e1") == (4, 0)

    for invalid_name in ["5B", "C", "CC5", "C-1", ""]:
        _assert_value_error("Ghế không hợp lệ", lambda s=invalid_name: parse_seat(base_hall, s))

    for out_of_range_name in ["F1", "A11", "A0"]:
        _assert_value_error("Ghế ngoài phòng chiếu", lambda s=out_of_range_name: parse_seat(base_hall, s))

   
    sample = make_sample_hall()
    assert free_count(sample) == (44, 50)
    assert book(sample, "a5") == "A5"
    assert sample[0][4] == "X"
    _assert_value_error("Ghế A5 đã có người đặt", lambda: book(sample, "A5"))

    assert cancel(sample, "c6") == "C6"
    assert sample[2][5] == "."
    _assert_value_error("Ghế C6 chưa được đặt", lambda: cancel(sample, "C6"))

    
    cancel(sample, "A5")
    book(sample, "C6")
    assert free_count(sample) == (44, 50)

   
    assert find_block(sample, 2) == ("A1", "A2")
    assert find_block(sample, 3) == ("A5", "A7")
    assert find_block(sample, 10) == ("B1", "B10")
    assert find_block(sample, 11) is None

    book(sample, "A6")
    assert find_block(sample, 4) == ("A7", "A10")
    assert find_block(make_hall(1, 1), 1) == ("A1", "A1")
   
    big_hall = make_hall(26, 30)
    for r_idx in range(26):
        for c_idx in range(0, 30, 2):
            big_hall[r_idx][c_idx] = "X"
    assert find_block(big_hall, 2) is None

   
    cli_inputs = "\n".join(
        [
            "1",
            "4",
            "3",
            "2",
            "a5",
            "2",
            "A5",
            "3",
            "c6",
            "3",
            "C6",
            "2",
            "F1",
            "2",
            "B11",
            "2",
            "5B",
            "4",
            "10",
            "4",
            "11",
            "1",
            "x",
            "5",
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=cli_inputs,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        env={**os.environ, "PYTHONUTF8": "1"},
        check=False,
    )
    out = proc.stdout
    expected_lines = [
        "A  . . X X . . . . . .",
        "Còn trống 44/50 ghế",
        "Gợi ý: A5 đến A7",
        "Đã đặt ghế A5.",
        "Lỗi: Ghế A5 đã có người đặt",
        "Đã hủy ghế C6.",
        "Lỗi: Ghế C6 chưa được đặt",
        "Lỗi: Ghế ngoài phòng chiếu",
        "Lỗi: Ghế ngoài phòng chiếu",
        "Lỗi: Ghế không hợp lệ",
        "Gợi ý: B1 đến B10",
        "Lỗi: Số người phải là số nguyên từ 1 đến 10",
        "A  . . X X X . . . . .",
        "Còn trống 44/50 ghế",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Chúc quý khách xem phim vui vẻ!",
    ]

    pos = 0
    for line in expected_lines:
        idx = out.find(line, pos)
        assert idx >= 0, f"Thiếu hoặc sai thứ tự dòng: {line}"
        pos = idx + len(line)

    print("Tat ca 6 muc kiem tra deu dat!")


if __name__ == "__main__":
    run_tests()