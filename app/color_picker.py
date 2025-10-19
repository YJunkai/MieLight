from PyQt6.QtWidgets import QColorDialog
from PyQt6.QtGui import QColor

from app.state_manager import state_manager

class ColorPicker(QColorDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setOption(QColorDialog.ColorDialogOption.NoButtons)
        self.currentColorChanged.connect(self.on_color_changed)

    def on_color_changed(self, color):
        state_manager.current_color = color

    def closeEvent(self, event):
        # Prevent the dialog from being destroyed on close
        event.ignore()
        self.hide()