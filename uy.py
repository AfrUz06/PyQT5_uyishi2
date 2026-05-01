import json
from PyQt5.QtWidgets import *

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Surovnoma")

        self.name = QLineEdit()
        self.second = QLineEdit()
        self.age = QLineEdit()

        self.male = QRadioButton("M")
        self.female = QRadioButton("F")
        self.male.setChecked(True)

        g_layout = QHBoxLayout()
        g_layout.addWidget(self.male)
        g_layout.addWidget(self.female)

        self.shaxar = QComboBox()
        self.shaxar.addItems([
            "Toshkent", "Samarqand", "Buxoro",
            "Andijon", "Qashqadaryo", "Surxondaryo",
            "Farg'ona", "Xorazm", "Namangan"
        ])

        self.submit_btn = QPushButton("submit")
        self.exit_btn = QPushButton("exit")

        self.submit_btn.clicked.connect(self.submit)
        self.exit_btn.clicked.connect(self.close)  

        layout = QFormLayout()
        layout.addRow("Name:", self.name)
        layout.addRow("Second:", self.second)
        layout.addRow("Age:", self.age)
        layout.addRow("Jins:", g_layout)
        layout.addRow("Shahar:", self.shaxar)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.submit_btn)
        btn_layout.addWidget(self.exit_btn)

        layout.addRow(btn_layout)

        self.setLayout(layout)

    def submit(self):
        data = {
            "name": self.name.text(),
            "second": self.second.text(),
            "age": self.age.text(),
            "jins": "Erkak" if self.male.isChecked() else "Ayol",
            "shahar": self.shaxar.currentText()
        }

        file = "data.json"

        try:
            with open(file, "r") as f:
                old = json.load(f)
        except:
            old = []

        old.append(data)

        with open(file, "w") as f:
            json.dump(old, f, indent=4)

        QMessageBox.information(self, "Success", "Muvaffaqiyatli qo‘shildi!")

        self.name.clear()
        self.second.clear()
        self.age.clear()
        self.male.setChecked(True)
        self.shaxar.setCurrentIndex(0)


app = QApplication([])
window = MyWindow()
window.show()
app.exec_()


