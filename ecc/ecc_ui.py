import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.ecc import Ui_MainWindow
import requests

BASE_URL = "http://127.0.0.1:5000/api/ecc"


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.pushButton_2.clicked.connect(self.call_api_verify)

    # ── helpers ────────────────────────────────────────────────────────────────

    def show_info(self, text):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Information)
        msg.setText(text)
        msg.exec_()

    def show_error(self, text):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Critical)
        msg.setWindowTitle("Error")
        msg.setText(text)
        msg.exec_()

    def _check_response(self, response):
        data = response.json()
        if response.status_code != 200:
            raise Exception(data.get("error", "Unknown server error"))
        return data

    # ── API calls ──────────────────────────────────────────────────────────────

    def call_api_gen_keys(self):
        try:
            response = requests.get(f"{BASE_URL}/generate_keys")
            data = self._check_response(response)
            self.show_info(data["message"])
        except requests.exceptions.ConnectionError:
            self.show_error("Cannot connect to server. Make sure api.py is running.")
        except Exception as e:
            self.show_error(str(e))

    def call_api_sign(self):
        try:
            payload  = {"message": self.ui.txt_info.toPlainText()}
            response = requests.post(f"{BASE_URL}/sign", json=payload)
            data     = self._check_response(response)
            self.ui.textEdit_2.setText(data["signature"])
            self.show_info("Signed Successfully")
        except requests.exceptions.ConnectionError:
            self.show_error("Cannot connect to server. Make sure api.py is running.")
        except Exception as e:
            self.show_error(str(e))

    def call_api_verify(self):
        try:
            payload = {
                "message":   self.ui.txt_info.toPlainText(),
                "signature": self.ui.textEdit_2.toPlainText()
            }
            response = requests.post(f"{BASE_URL}/verify", json=payload)
            data     = self._check_response(response)
            if data["is_verified"]:
                self.show_info("Signature verified successfully")
            else:
                self.show_error("Verification failed: signature does not match")
        except requests.exceptions.ConnectionError:
            self.show_error("Cannot connect to server. Make sure api.py is running.")
        except Exception as e:
            self.show_error(str(e))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
