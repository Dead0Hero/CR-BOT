from PySide6.QtWidgets import QApplication

from gui.main_window import MainWindow


class HomebotApplication:
    """Main application class."""

    def __init__(self, argv):
        self.app = QApplication(argv)

        self.app.setApplicationName("Homebot AI")
        self.app.setOrganizationName("DeadHero")

        self.window = MainWindow()

    def run(self) -> int:
        self.window.show()
        return self.app.exec()