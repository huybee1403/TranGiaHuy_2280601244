from QuanLySinhVien import QuanLySinhVien

qlsv = QuanLySinhVien()

while True:
    print("\n")
    print("======================================================")
    print("          CHUONG TRINH QUAN LY SINH VIEN")
    print("======================================================")
    print("1. Them sinh vien")
    print("2. Cap nhat thong tin sinh vien theo ID")
    print("3. Xoa sinh vien theo ID")
    print("4. Tim kiem sinh vien theo ten")
    print("5. Sap xep sinh vien theo diem trung binh")
    print("6. Sap xep sinh vien theo ten chuyen nganh")
    print("7. Hien thi danh sach sinh vien")
    print("8. Thoat")
    print("======================================================")

    try:
        key = int(input("Nhap tuy chon: "))
    except ValueError:
        print("Vui long nhap so tu 1 den 8!")
        continue

    if key == 1:
        print("\n1. Them sinh vien")
        qlsv.nhapSinhVien()

    elif key == 2:
        if qlsv.soLuongSinhVien() > 0:
            print("\n2. Cap nhat thong tin sinh vien")
            try:
                ID = int(input("Nhap ID sinh vien can cap nhat: "))
                qlsv.updateSinhVien(ID)
            except ValueError:
                print("ID phai la so nguyen!")
        else:
            print("\nDanh sach sinh vien trong!")

    elif key == 3:
        if qlsv.soLuongSinhVien() > 0:
            print("\n3. Xoa sinh vien")
            try:
                ID = int(input("Nhap ID sinh vien can xoa: "))
                qlsv.deleteById(ID)
            except ValueError:
                print("ID phai la so nguyen!")
        else:
            print("\nDanh sach sinh vien trong!")

    elif key == 4:
        if qlsv.soLuongSinhVien() > 0:
            print("\n4. Tim kiem sinh vien theo ten")

            name = input("Nhap ten sinh vien can tim: ")

            searchResult = qlsv.findByName(name)

            qlsv.showSinhVien(searchResult)
        else:
            print("\nDanh sach sinh vien trong!")

    elif key == 5:
        if qlsv.soLuongSinhVien() > 0:
            print("\n5. Sap xep sinh vien theo diem trung binh")

            qlsv.sortByDiemTB()

            qlsv.showSinhVien(qlsv.getListSinhVien())
        else:
            print("\nDanh sach sinh vien trong!")

    elif key == 6:
        if qlsv.soLuongSinhVien() > 0:
            print("\n6. Sap xep sinh vien theo ten chuyen nganh")

            qlsv.sortByName()

            qlsv.showSinhVien(qlsv.getListSinhVien())
        else:
            print("\nDanh sach sinh vien trong!")

    elif key == 7:
        print("\n7. Hien thi danh sach sinh vien")

        qlsv.showSinhVien(qlsv.getListSinhVien())

    elif key == 8:
        print("\nBan da chon thoat chuong trinh!")
        break

    else:
        print("\nKhong co chuc nang nay!")
        print("Vui long chon lai trong menu.")
