# pip install PyQt5
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QFrame
from PyQt5.QtGui import QPainter, QLinearGradient, QColor
from PyQt5.QtCore import Qt, QRect

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Glassmorphism Card with Gradient Background")
        self.resize(1200, 700)

        # ---- glass card ----
        self.card = QFrame(self)
        self.card.setGeometry(
            int(self.width()*0.1),
            int(self.height()*0.15),
            int(self.width()*0.8),
            int(self.height()*0.7)
        )
        # glass style
        self.card.setStyleSheet("""
            QFrame {
                background-color: rgba(255,255,255,0.08);
                border: 1px solid rgba(255,255,255,0.25);
                border-radius: 16px;
            }
        """)

    def paintEvent(self, event):
        # draw vertical gradient background on the window itself
        painter = QPainter(self)
        gradient = QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QColor("#4f77ff"))   # top color
        gradient.setColorAt(1, QColor("#c2e9fb"))   # bottom color
        painter.fillRect(QRect(0, 0, self.width(), self.height()), gradient)

    def resizeEvent(self, event):
        # reposition card proportionally when window resizes
        self.card.setGeometry(
            int(self.width()*0.1),
            int(self.height()*0.15),
            int(self.width()*0.8),
            int(self.height()*0.7)
        )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())