#!/usr/bin/env python3
"""
Hello World KDE — Simple Hello World app for KDE Neon
Author: seu-usuario
License: MIT
"""

import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QLabel, QPushButton
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

# ─────────────────────────────────────────────────────────────
#  Stylesheet  (Catppuccin Mocha palette)
# ─────────────────────────────────────────────────────────────
STYLE = """
QMainWindow, QWidget { background-color: #1e1e2e; }

QLabel#title {
    color: #cdd6f4;
    background: transparent;
}

QLabel#subtitle {
    color: #a6e3a1;
    background: transparent;
}

QPushButton {
    background-color: #313244;
    color: #cdd6f4;
    border: 1px solid #45475a;
    border-radius: 8px;
    padding: 8px 28px;
    font-size: 13px;
    font-family: "Noto Sans";
}
QPushButton:hover   { background-color: #45475a; }
QPushButton:pressed { background-color: #585b70; }
"""


# ─────────────────────────────────────────────────────────────
#  Main Window
# ─────────────────────────────────────────────────────────────
class HelloWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hello World — KDE Neon")
        self.setMinimumSize(480, 280)
        self.setStyleSheet(STYLE)
        self._build_ui()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(12)
        central.setLayout(layout)

        # Main title
        title = QLabel("🖥️  Hello, World!")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Noto Sans", 30, QFont.Bold))

        # Subtitle
        subtitle = QLabel("KDE Neon  •  Python 3  •  PyQt5")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setFont(QFont("Noto Sans", 13))

        # Close button
        btn = QPushButton("Fechar")
        btn.setFixedWidth(140)
        btn.clicked.connect(self.close)

        layout.addStretch()
        layout.addWidget(title)
        layout.addSpacing(8)
        layout.addWidget(subtitle)
        layout.addSpacing(20)
        layout.addWidget(btn, alignment=Qt.AlignCenter)
        layout.addStretch()


# ─────────────────────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────────────────────
def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Hello World KDE")

    window = HelloWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
