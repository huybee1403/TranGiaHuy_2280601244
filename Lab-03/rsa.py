import sys
import requests
from PyQt5 import QtWidgets
from ui.ui_rsa import Ui_RSAWindow

API = "http://127.0.0.1:5001/api/rsa"


class RSAWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_RSAWindow()
        self.ui.setupUi(self)
        self.ui.btn_generate_keys.clicked.connect(self.generate_keys)
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)
        self.ui.btn_sign.clicked.connect(self.sign)
        self.ui.btn_verify.clicked.connect(self.verify)

    def post(self, action, data=None):
        response = requests.post(f"{API}/{action}", json=data or {}, timeout=20)
        response.raise_for_status()
        return response.json()

    def show_error(self, title, error):
        QtWidgets.QMessageBox.critical(self, title, str(error))

    def generate_keys(self):
        try:
            result = self.post("generate_keys")
            self.ui.txt_information.setPlainText(
                "Tạo khóa thành công\nPublic key: " + result["public_key"]
                + "\nPrivate key: " + result["private_key"]
            )
        except (requests.RequestException, KeyError, TypeError) as error:
            self.show_error("RSA error", error)

    def encrypt(self):
        try:
            result = self.post("encrypt", {"plain_text": self.ui.txt_plain_text.toPlainText()})
            self.ui.txt_cipher_text.setPlainText(result["encrypted_text"])
            self.ui.txt_information.setPlainText("Mã hóa thành công.")
        except (requests.RequestException, KeyError, TypeError) as error:
            self.show_error("RSA error", error)

    def decrypt(self):
        try:
            result = self.post("decrypt", {"cipher_text": self.ui.txt_cipher_text.toPlainText().strip()})
            self.ui.txt_plain_text.setPlainText(result["decrypted_text"])
            self.ui.txt_information.setPlainText("Giải mã thành công.")
        except (requests.RequestException, KeyError, TypeError) as error:
            self.show_error("RSA error", error)

    def sign(self):
        try:
            result = self.post("sign", {"message": self.ui.txt_plain_text.toPlainText()})
            self.ui.txt_signature.setPlainText(result["signature"])
            self.ui.txt_information.setPlainText("Tạo chữ ký thành công.")
        except (requests.RequestException, KeyError, TypeError) as error:
            self.show_error("RSA error", error)

    def verify(self):
        try:
            result = self.post("verify", {
                "message": self.ui.txt_plain_text.toPlainText(),
                "signature": self.ui.txt_signature.toPlainText().strip(),
            })
            self.ui.txt_information.setPlainText(
                "Chữ ký hợp lệ." if result["is_valid"] else "Chữ ký không hợp lệ."
            )
        except (requests.RequestException, KeyError, TypeError) as error:
            self.show_error("RSA error", error)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = RSAWindow()
    window.show()
    sys.exit(app.exec_())
