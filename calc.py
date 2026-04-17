from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout,
    QLineEdit, QPushButton
)
from PyQt5.QtCore import Qt
import sys
from math import sqrt


class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculator")
        self.setFixedSize(320, 400)

        self.current_value = ""
        self.accumulated_result = None
        self.operator = None

        main_layout = QVBoxLayout()
        main_layout.setSpacing(5)

        self.display = QLineEdit()
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFixedHeight(60)
        self.display.setReadOnly(True)

        main_layout.addWidget(self.display)

        grid = QGridLayout()
        grid.setSpacing(5)

        buttons = [
            ('√', 1, 0), ('x²', 1, 1), ('%', 1, 2), ('/', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('*', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('-', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
            ('+/-', 5, 0), ('0', 5, 1),
            ('.', 5, 2), ('CE', 5, 3)
        ]

        for text, row, col in buttons:
            button = QPushButton(text)
            button.setFixedSize(60, 50)
            button.clicked.connect(self.on_button_click)
            grid.addWidget(button, row, col)

        btn_eq = QPushButton('=')
        btn_eq.setFixedHeight(50)
        btn_eq.clicked.connect(self.on_button_click)
        grid.addWidget(btn_eq, 0, 2, 1, 2)

        btn_c = QPushButton('C')
        btn_c.setFixedHeight(50)
        btn_c.clicked.connect(self.on_button_click)
        grid.addWidget(btn_c, 0, 0, 1, 2)

        main_layout.addLayout(grid)
        self.setLayout(main_layout)

    def on_button_click(self):
        button = self.sender()
        text = button.text()

        if text.isdigit():
            self.current_value += text
            self.display.setText(self.current_value)

        elif text == '.':
            if '.' not in self.current_value:
                if self.current_value == "":
                    self.current_value = "0."
                else:
                    self.current_value += '.'
                self.display.setText(self.current_value)

        elif text in ['+', '-', '*', '/']:
            if self.current_value:
                self.apply_pending_operation()
                self.operator = text
                self.current_value = ""

        elif text == '=':
            self.calculate_result()

        elif text == 'C':
            self.clear()

        elif text == 'CE':
            self.current_value = self.current_value[:-1]
            self.display.setText(self.current_value)

        elif text == '√':
            if self.current_value:
                num = float(self.current_value)
                result = sqrt(num)
                self.display.setText(str(result))
                self.current_value = str(result)

        elif text == 'x²':
            if self.current_value:
                num = float(self.current_value)
                result = num ** 2
                self.display.setText(str(result))
                self.current_value = str(result)

        elif text == '%':
            if self.current_value:
                num = float(self.current_value)
                result = num / 100
                self.display.setText(str(result))
                self.current_value = str(result)

        elif text == '+/-':
            if self.current_value:
                if self.current_value.startswith('-'):
                    self.current_value = self.current_value[1:]
                else:
                    self.current_value = '-' + self.current_value
                self.display.setText(self.current_value)

    def apply_pending_operation(self):
        current_as_float = float(self.current_value)

        if self.accumulated_result is None:
            self.accumulated_result = current_as_float
            return

        if self.operator == '+':
            self.accumulated_result += current_as_float
        elif self.operator == '-':
            self.accumulated_result -= current_as_float
        elif self.operator == '*':
            self.accumulated_result *= current_as_float
        elif self.operator == '/':
            if current_as_float == 0:
                self.display.setText("Error")
                self.clear()
                return
            self.accumulated_result /= current_as_float

        self.display.setText(str(self.accumulated_result))

    def calculate_result(self):
        if self.accumulated_result is None and not self.current_value:
            return

        if self.operator is None:
            self.display.setText(self.current_value)
            return

        if not self.current_value:
            return

        self.apply_pending_operation()

        self.current_value = str(self.accumulated_result)
        self.accumulated_result = None
        self.operator = None

    def clear(self):
        self.current_value = ""
        self.accumulated_result = None
        self.operator = None
        self.display.clear()


app = QApplication(sys.argv)
window = Calculator()
window.show()
sys.exit(app.exec_())