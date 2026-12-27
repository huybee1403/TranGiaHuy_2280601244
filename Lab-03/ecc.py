import sys
import requests
from PyQt5 import QtWidgets
from ui.ui_ecc import Ui_ECCWindow

API = "http://127.0.0.1:5001/api/ecc"


class ECCWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_ECCWindow()
        self.ui.setupUi(self)
        self.ui.btn_generate_keys.clicked.connect(self.generate_keys)
        self.ui.btn_sign.clicked.connect(self.sign)
        self.ui.btn_verify.clicked.connect(self.verify)

    def post(self, action, data=None):
        response = requests.post(f"{API}/{action}", json=data or {}, timeout=20)
        response.raise_for_status()
        return response.json()

    def generate_keys(self):
        try:
            result = self.post("generate_keys")
            self.ui.txt_information.setPlainText(
                "Tạo khóa thành công\nPublic key: " + result["public_key"]
                + "\nPrivate key: " + result["private_key"]
            )
        except (requests.RequestException, KeyError, TypeError) as error:
            QtWidgets.QMessageBox.critical(self, "ECC error", str(error))

    def sign(self):
        try:
            result = self.post("sign", {"message": self.ui.txt_message.toPlainText()})
            self.ui.txt_signature.setPlainText(result["signature"])
            self.ui.txt_information.setPlainText("Tạo chữ ký thành công.")
        except (requests.RequestException, KeyError, TypeError) as error:
            QtWidgets.QMessageBox.critical(self, "ECC error", str(error))

    def verify(self):
        try:
            result = self.post("verify", {
                "message": self.ui.txt_message.toPlainText(),
                "signature": self.ui.txt_signature.toPlainText().strip(),
            })
            valid = result["is_valid"]
            self.ui.txt_result.setPlainText(
                "Chữ ký hợp lệ." if valid else "Chữ ký không hợp lệ."
            )
            self.ui.txt_information.setPlainText("Xác thực chữ ký hoàn tất.")
        except (requests.RequestException, KeyError, TypeError) as error:
            QtWidgets.QMessageBox.critical(self, "ECC error", str(error))


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = ECCWindow()
    window.show()
    sys.exit(app.exec_())
