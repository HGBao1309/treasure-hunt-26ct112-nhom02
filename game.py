import msvcrt
import os

ban_do = [
    "..X..X..",
    "X...X..X",
    "..XX..X.",
    ".X...X..",
    "...X...X",
    "X...XX.O",
]

def doc_phim():
    phim = msvcrt.getwch()
    if phim in ("\xe0", "\x00"):  # Phím mũi tên trên Windows có hai mã.
        huong = {"H": "len", "P": "xuong", "K": "trai", "M": "phai"}
        return huong.get(msvcrt.getwch(), "")
    return phim.lower()

def ve_ban_do(hang, cot, so_buoc, trang_thai):
    os.system("cls")
    for i, dong in enumerate(ban_do):
        for j, o in enumerate(dong):
            if (i, j) == (hang, cot):
                o = "A"
            print(o, end=" ")
        print()
    print(f"Bước {so_buoc}   ↑ ↓ ← →   R: lại   Q: thoát")
    if trang_thai == "thua":
        print("Ban da thua")
    elif trang_thai == "thang":
        print("Ban da tim duoc kho bau")

def choi():
    while True:  # Mỗi ván bắt đầu ở góc trên bên trái.
        hang, cot, so_buoc = 0, 0, 0
        trang_thai = "dang choi"
        while True:
            ve_ban_do(hang, cot, so_buoc, trang_thai)
            phim = doc_phim()
            if phim == "q":
                return
            if phim == "r":
                break
            if trang_thai != "dang choi":
                continue

            if phim == "len" and hang > 0:
                hang -= 1
            elif phim == "xuong" and hang < len(ban_do) - 1:
                hang += 1
            elif phim == "trai" and cot > 0:
                cot -= 1
            elif phim == "phai" and cot < len(ban_do[hang]) - 1:
                cot += 1
            else:
                continue

            so_buoc += 1
            if ban_do[hang][cot] == "X":
                trang_thai = "thua"
            elif ban_do[hang][cot] == "O":
                trang_thai = "thang"

if __name__ == "__main__":
    choi()
