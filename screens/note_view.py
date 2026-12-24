import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget


class NoteView(QWidget):
    """ノート編集・暗記画面のベースWidget"""

    def __init__(self, parent=None):
        super().__init__(parent)


def main() -> int:
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.setWindowTitle("かくすとテスト - ノート画面")
    window.resize(960, 640)

    note_view = NoteView(window)
    window.setCentralWidget(note_view)

    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())