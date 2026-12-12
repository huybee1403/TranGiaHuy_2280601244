from SinhVien import SinhVien


class QuanLySinhVien:

    def __init__(self):
        self.listSinhVien = []

    # Tu dong tao ID cho sinh vien
    def generateID(self):
        if len(self.listSinhVien) == 0:
            return 1

        maxID = self.listSinhVien[0]._id

        for sv in self.listSinhVien:
            if maxID < sv._id:
                maxID = sv._id

        return maxID + 1

    # Dem so luong sinh vien
    def soLuongSinhVien(self):
        return len(self.listSinhVien)

    # Nhap thong tin sinh vien
    def nhapSinhVien(self):
        svID = self.generateID()

        print("\n========== NHAP THONG TIN SINH VIEN ==========")

        name = input("Nhap ten sinh vien: ").strip()
        sex = input("Nhap gioi tinh sinh vien: ").strip()
        major = input("Nhap chuyen nganh cua sinh vien: ").strip()

        while True:
            try:
                diemTB = float(input("Nhap diem cua sinh vien: "))

                if 0 <= diemTB <= 10:
                    break

                print("Diem phai nam trong khoang 0 den 10!")

            except ValueError:
                print("Vui long nhap diem bang so!")

        sv = SinhVien(svID, name, sex, major, diemTB)

        self.xepLoaiHocLuc(sv)

        self.listSinhVien.append(sv)

        print("\nThem sinh vien thanh cong!")
        print("Ma sinh vien vua tao:", svID)

    # Tim sinh vien theo ID
    def findByID(self, ID):
        for sv in self.listSinhVien:
            if sv._id == ID:
                return sv

        return None

    # Cap nhat thong tin sinh vien theo ID
    def updateSinhVien(self, ID):
        sv = self.findByID(ID)

        if sv is not None:
            print("\n========== CAP NHAT SINH VIEN ==========")

            name = input("Nhap ten sinh vien moi: ").strip()
            sex = input("Nhap gioi tinh sinh vien moi: ").strip()
            major = input("Nhap chuyen nganh moi: ").strip()

            while True:
                try:
                    diemTB = float(input("Nhap diem sinh vien moi: "))

                    if 0 <= diemTB <= 10:
                        break

                    print("Diem phai tu 0 den 10!")

                except ValueError:
                    print("Vui long nhap diem bang so!")

            sv._name = name
            sv._sex = sex
            sv._major = major
            sv._diemTB = diemTB

            self.xepLoaiHocLuc(sv)

            print("\nCap nhat sinh vien thanh cong!")

        else:
            print("Sinh vien co ID = {} khong ton tai!".format(ID))

    # Xoa sinh vien theo ID
    def deleteById(self, ID):
        sv = self.findByID(ID)

        if sv is not None:
            self.listSinhVien.remove(sv)
            print("Da xoa sinh vien co ID =", ID)
            return True

        print("Sinh vien co ID =", ID, "khong ton tai.")
        return False

    # Tim kiem sinh vien theo ten
    def findByName(self, keyword):
        listSV = []

        for sv in self.listSinhVien:
            if keyword.lower() in sv._name.lower():
                listSV.append(sv)

        return listSV

    # Sap xep sinh vien theo ID
    def sortByID(self):
        self.listSinhVien.sort(
            key=lambda x: x._id
        )

    # Sap xep sinh vien theo ten chuyen nganh
    def sortByName(self):
        self.listSinhVien.sort(
            key=lambda x: x._major.lower()
        )

    # Sap xep sinh vien theo diem trung binh
    def sortByDiemTB(self):
        self.listSinhVien.sort(
            key=lambda x: x._diemTB,
            reverse=True
        )

    # Xep loai hoc luc
    def xepLoaiHocLuc(self, sv):
        if sv._diemTB >= 8:
            sv._hocLuc = "Gioi"

        elif sv._diemTB >= 6.5:
            sv._hocLuc = "Kha"

        elif sv._diemTB >= 5:
            sv._hocLuc = "Trung binh"

        else:
            sv._hocLuc = "Yeu"

    # Hien thi danh sach sinh vien
    def showSinhVien(self, listSV):
        if len(listSV) == 0:
            print("\nDanh sach sinh vien trong!")
            return

        print("\n" + "=" * 95)

        print(
            "{:<8}{:<25}{:<12}{:<20}{:<12}{:<15}".format(
                "ID",
                "Ten",
                "Gioi tinh",
                "Chuyen nganh",
                "Diem TB",
                "Hoc luc"
            )
        )

        print("-" * 95)

        for sv in listSV:
            print(sv)

        print("=" * 95)

    # Lay danh sach sinh vien
    def getListSinhVien(self):
        return self.listSinhVien
