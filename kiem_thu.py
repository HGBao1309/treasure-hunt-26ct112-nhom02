from unittest.mock import patch

import game


duong_thang = "→↓↓←↓↓→→↑→→↓→→↓→"
ma_phim = {"↑": "\xe0H", "↓": "\xe0P", "←": "\xe0K", "→": "\xe0M"}

cac_ca = [
    ("Mở rồi thoát", "Q", (0, 0, 0, "dang choi")),
    ("Biên trên", "↑", (0, 0, 0, "dang choi")),
    ("Biên trái", "←", (0, 0, 0, "dang choi")),
    ("Phím lạ", "Z", (0, 0, 0, "dang choi")),
    ("Sang phải", "→", (0, 1, 1, "dang choi")),
    ("Xuống ô trống", "→↓", (1, 1, 2, "dang choi")),
    ("Lên ô trống", "→↓↑", (0, 1, 3, "dang choi")),
    ("Sang trái", "→←", (0, 0, 2, "dang choi")),
    ("Chạm mìn", "→→", (0, 2, 2, "thua")),
    ("Khóa sau thua", "→→←", (0, 2, 2, "thua")),
    ("Chơi lại sau thua", "→→R", (0, 0, 0, "dang choi")),
    ("Biên dưới", "→↓↓←↓↓→→↓↓", (5, 2, 9, "dang choi")),
    ("Đến kho tàng", duong_thang, (5, 7, 16, "thang")),
    ("Khóa sau thắng", duong_thang + "←", (5, 7, 16, "thang")),
    ("Chơi lại sau thắng", duong_thang + "R", (0, 0, 0, "dang choi")),
]


def chay_thu(day_phim):
    if not day_phim.endswith("Q"):
        day_phim += "Q"
    du_lieu = "".join(ma_phim.get(phim, phim) for phim in day_phim)
    with patch("msvcrt.getwch", side_effect=du_lieu) as doc:
        with patch.object(game, "ve_ban_do") as ve:
            game.choi()
    if doc.call_count != len(du_lieu):
        raise AssertionError("Chương trình kết thúc trước khi đọc hết phím.")
    return ve.call_args[0]


if __name__ == "__main__":
    dat = 0
    for ten, phim, mong_doi in cac_ca:
        thuc_te = chay_thu(phim)
        if thuc_te == mong_doi:
            dat += 1
            print("ĐẠT |", ten, "|", phim, "|", thuc_te)
        else:
            print("SAI |", ten, "|", phim, "|", thuc_te, "| Cần có", mong_doi)
    print(f"Tổng cộng: {dat}/{len(cac_ca)} đạt.")
    if dat != len(cac_ca):
        raise SystemExit(1)
