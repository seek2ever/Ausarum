import os
import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
)

from ausarum.database import DatabaseWorker
from ausarum.books import ScanBookFiles

class TestDatabaseMethod:
    def test_scan_book_files(self):
        app = QApplication(sys.argv)
        worker = DatabaseWorker(r"tests\test.db")
        worker.initialize()
        scaner = ScanBookFiles()
        scaner.select_directory()
        result = worker._select_one(
            "SELECT * FROM books_information where book_name=?", ("光绪朝会典合集",)
            )
        print(result)
        worker.close_database()

TestDatabaseMethod().test_scan_book_files()

