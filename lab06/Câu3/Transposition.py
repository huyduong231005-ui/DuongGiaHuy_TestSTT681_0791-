import sys
from PyQt6 import QtWidgets, uic
# Import thuật toán từ file api vừa tạo
from cipher_api import encrypt_transposition, decrypt_transposition

class TranspositionApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('transposition_ui.ui', self) 
        
        self.btn_encrypt.clicked.connect(self.encrypt_logic)
        self.btn_decrypt.clicked.connect(self.decrypt_logic)

    def encrypt_logic(self):
        plaintext = self.txt_input.toPlainText()
        key_str = self.input_key.toPlainText().strip()
        
        if not plaintext or not key_str.isdigit():
            self.txt_output.setPlainText("Vui lòng nhập văn bản và khóa (số nguyên)!")
            return

        # Chỉ việc gọi hàm API ra dùng
        result = encrypt_transposition(plaintext, int(key_str))
        self.txt_output.setPlainText(f"Bản mã:\n{result}")

    def decrypt_logic(self):
        ciphertext = self.txt_input.toPlainText()
        key_str = self.input_key.toPlainText().strip()

        if not ciphertext or not key_str.isdigit():
            self.txt_output.setPlainText("Vui lòng nhập bản mã và khóa (số nguyên)!")
            return

        # Chỉ việc gọi hàm API ra dùng
        result = decrypt_transposition(ciphertext, int(key_str))
        self.txt_output.setPlainText(f"Bản rõ:\n{result}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = TranspositionApp()
    window.show()
    sys.exit(app.exec())