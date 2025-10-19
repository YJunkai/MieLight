from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPalette, QColor

from app.state_manager import state_manager
from app.color_picker import ColorPicker
from app.toolbar import Toolbar

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MieLight")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.showFullScreen()

        self.color_picker = ColorPicker(self)
        self.toolbar = Toolbar(self)
        self.addToolBar(self.toolbar)

        self.toolbar.color_button.clicked.connect(self.toggle_color_picker)
        self.toolbar.exit_button.clicked.connect(self.close)

        state_manager.color_changed.connect(self.on_color_changed)
        self.on_color_changed(state_manager.current_color)

    def on_color_changed(self, color):
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, color)
        self.setPalette(palette)

    def toggle_color_picker(self):
        if self.color_picker.isVisible():
            self.color_picker.hide()
        else:
            self.color_picker.show()

    def mousePressEvent(self, event):
        if self.color_picker.isVisible():
            self.color_picker.hide()
        super().mousePressEvent(event)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        super().keyPressEvent(event)