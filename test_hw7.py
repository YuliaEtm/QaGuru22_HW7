from zipfile import ZipFile
import os
import io
import pytest
from pypdf import PdfReader
from openpyxl import load_workbook
import csv


# TMP_DIR = os.path.join(os.getcwd(), "data")
path_zip = os.path.join(os.getcwd(), "data", "data_zip.zip")


files = ["cut_files.csv", "item_facts.xlsx", "home_work.pdf"]


@pytest.fixture(scope='module')
def create_archive():
    # создаем архив
    if not os.path.exists('data'):
        os.mkdir('data')
    # path_zip = os.path.join(os.getcwd(), "data", "data_zip.zip")

    with ZipFile(path_zip, 'w') as zip_file:
        for file in files:  # добавляем файлы в архив
            add_file = os.path.join(os.getcwd(), "data", file)
            zip_file.write(add_file, os.path.basename(add_file))


def test_check_zip_pdf(create_archive):
    with ZipFile(path_zip, 'r') as zip_file:
        with zip_file.open(files[2]) as pdf_file:

            reader = PdfReader((io.BytesIO(pdf_file.read())))
            # print(len(reader.pages))

            text_pdf = reader.pages[0].extract_text()
            # print(text_pdf)
            assert "Положить его в ресурсы" in text_pdf


def test_check_zip_xlsx(create_archive):
    with ZipFile(path_zip, 'r') as zip_file:
        with zip_file.open(files[1]) as xlsx_file:

            workbook = load_workbook(xlsx_file)
            sheet = workbook.active

            column2_name = sheet.cell(row=1, column=2).value
            # print(column2_name)
            assert 'item_id' == column2_name


def test_check_zip_csv(create_archive):
    with ZipFile(path_zip, 'r') as zip_file:
        with zip_file.open(files[0]) as csv_file:
            content = csv_file.read().decode('utf-8-sig')
            csvreader = list(csv.reader(content.splitlines()))
            # print(csvreader)

            column_names = csvreader[0]
            # print(column_names)
            assert ['id,"name","state","date_create","date_modified","cut_files_type"'] == column_names
