from io import BytesIO

import pytest

from py_tools.utils import ExcelUtil


def test_excel_round_trip():
    pytest.importorskip("pandas")
    pytest.importorskip("openpyxl")
    data = [{"id": 1, "name": "hui"}]
    buffer = BytesIO()

    ExcelUtil.list_to_excel(buffer, data)
    buffer.seek(0)

    assert ExcelUtil.read_excel(buffer) == data
