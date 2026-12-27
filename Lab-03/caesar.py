import sys
import requests
from PyQt5 import QtWidgets
from ui.ui_caesar import Ui_CaesarWindow

API = "http://127.0.0.1:5000/api/caesar"


class CaesarWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_CaesarWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)

    def send_request(self, mode):
        text = self.ui.txt_plain_text.text() if mode == "encrypt" else self.ui.txt_cipher_text.toPlainText()
        key_text = self.ui.txt_key.text().strip()
        if not key_text:
            QtWidgets.QMessageBox.warning(self, "Input error", "Vui lòng nhập key.")
            return
        try:
            key = int(key_text)
            field = "plain_text" if mode == "encrypt" else "cipher_text"
            result_field = "encrypted_message" if mode == "encrypt" else "decrypted_message"
            response = requests.post(
                f"{API}/{mode}", json={field: text, "key": key}, timeout=10
            )
            response.raise_for_status()
            self.ui.txt_cipher_text.setPlainText(response.json()[result_field])
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Input error", "Key phải là số nguyên.")
        except requests.RequestException as error:
            QtWidgets.QMessageBox.critical(self, "API error", str(error))
        except (KeyError, TypeError) as error:
            QtWidgets.QMessageBox.critical(self, "Response error", str(error))

    def encrypt(self):
        self.send_request("encrypt")

    def decrypt(self):
        self.send_request("decrypt")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = CaesarWindow()
    window.show()
    sys.exit(app.exec_())
