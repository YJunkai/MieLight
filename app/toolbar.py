from PyQt6.QtWidgets import QToolBar, QPushButton, QHBoxLayout
from PyQt6.QtCore import QSize
from PyQt6.QtGui import QIcon

class Toolbar(QToolBar):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.color_button = QPushButton()
        self.color_button.setIcon(QIcon("assets/icons/palette.svg"))
        self.color_button.setIconSize(QSize(32, 32))
        self.addWidget(self.color_button)

        self.exit_button = QPushButton()
        self.exit_button.setIcon(QIcon("assets/icons/exit.svg"))
        self.exit_button.setIconSize(QSize(32, 32))
        self.addWidget(self.exit_button)