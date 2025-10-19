from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtGui import QColor

class StateManager(QObject):
    color_changed = pyqtSignal(QColor)

    def __init__(self):
        super().__init__()
        self._current_color = QColor("#000000")

    @property
    def current_color(self):
        return self._current_color

    @current_color.setter
    def current_color(self, color):
        self._current_color = color
        self.color_changed.emit(self._current_color)

state_manager = StateManager()