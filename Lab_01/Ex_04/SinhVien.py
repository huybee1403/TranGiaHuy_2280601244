class SinhVien:
    def __init__(self, id, name, sex, major, diemTB):
        self._id = id
        self._name = name
        self._sex = sex
        self._major = major
        self._diemTB = diemTB
        self._hocLuc = ""

    # Hien thi thong tin sinh vien
    def __str__(self):
        return (
            f"{self._id:<8}"
            f"{self._name:<25}"
            f"{self._sex:<12}"
            f"{self._major:<20}"
            f"{self._diemTB:<12.2f}"
            f"{self._hocLuc:<15}"
        )
