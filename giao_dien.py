import os


def in_ban_do(ban_do, hang, cot, so_buoc, trang_thai):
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
