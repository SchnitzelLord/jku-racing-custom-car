import csv
import os
from pathlib import Path

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMainWindow, QListWidget, QGridLayout, QLabel, QListWidgetItem, QTableWidget, \
    QTableWidgetItem, QWidget, QPushButton, QFileDialog


class Table(QMainWindow):
    def __init__(self, csv_path: Path):
        super().__init__()

        self.input = csv_path
        self.cur_content: list[list] = []
        self.setWindowTitle("Input Tool")
        self.resize(1280, 720)
        central = QWidget()
        self.setCentralWidget(central)
        self.layout = QGridLayout(central)
        self.list = self.setup_file_list()
        self.table = self.setup_table()
        self.setup_button()
        self.list.currentItemChanged.connect(self.change_table)
        self.table.itemChanged.connect(self.update_cell)

    def showEvent(self, event):
        super().showEvent(event)

    def closeEvent(self, event):
        item: QListWidgetItem = self.list.currentItem()
        if item is not None:
            self.save_content(item)
        event.accept()


    def setup_file_list(self) -> QListWidget:
        file_list = QListWidget(self)
        file_list.setSelectionMode(QListWidget.SingleSelection)
        for file in os.scandir(self.input):
            if file.name.endswith(".csv"):
                path = file.path
                item = QListWidgetItem(f"{file.name}")
                item.setData(Qt.UserRole, path)
                file_list.addItem(item)
        file_title = QLabel(self)
        file_title.setText("File List")
        self.layout.addWidget(file_title, 1, 0)
        self.layout.addWidget(file_list, 2, 0)
        return file_list

    def setup_table(self) -> QTableWidget:
        table = QTableWidget(self)
        table_title = QLabel(self)
        table_title.setText("Current File Contents")
        self.layout.addWidget(table_title, 1, 1)
        self.layout.addWidget(table, 2, 1)
        return table

    def change_table(self, current: QListWidgetItem, previous: QListWidgetItem):
        self.save_content(previous)
        self.table.clear()
        path = current.data(Qt.UserRole)
        with open(path, 'r', newline='') as csvfile:
            reader = list(csv.reader(csvfile))
            self.cur_content = reader
            self.table.setRowCount(len(reader))
            self.table.setColumnCount(len(reader[0]))
            for i, row in enumerate(reader):
                for j, cell in enumerate(row):
                    item = QTableWidgetItem(f"{cell}")
                    self.table.setItem(i, j, item)

    def save_content(self, previous):
        if previous is not None:
            file_path = previous.data(Qt.UserRole)
            cleaned_list = []
            for row in self.cur_content:
                if row and row[0] != "":
                    cleaned_list.append(row)
            with open(file_path, 'w', newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerows(cleaned_list)

    def update_cell(self, cell):
        self.cur_content[self.table.row(cell)][self.table.column(cell)] = cell.text()

    def setup_button(self):
        button = QPushButton(self)
        button.setText("Import CSV")
        self.layout.addWidget(button, 0, 1)
        button.clicked.connect(self.read_file)

    def read_file(self):
        dialog = QFileDialog(self)
        dialog.setFileMode(QFileDialog.ExistingFile)
        path = None
        if dialog.exec_():
            file_names = dialog.selectedFiles()
            if dialog.selectedFiles()[0].endswith(".csv"):
                path = Path(file_names[0])
        if path is not None:
            with open(path, 'r', newline='') as csvfile:
                reader = list(csv.reader(csvfile))
                self.cur_content = reader
            self.save_content(self.list.currentItem())
            self.table.update()
