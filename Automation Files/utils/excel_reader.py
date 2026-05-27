# utils/excel_reader.py
# ============================================================
# ExcelReader is a lightweight helper that reads test data
# rows from an .xlsx workbook into plain Python dicts.
# Keeping test data in Excel lets non-engineers update
# credentials and expected values without touching code.
# ============================================================

import openpyxl
from typing import List, Dict, Any


class ExcelReader:
    """
    Reads rows from a named sheet in an Excel workbook and
    returns them as a list of dicts keyed by the header row.
    """

    def __init__(self, file_path: str) -> None:
        """
        Args:
            file_path: Absolute or relative path to the .xlsx file.
        """
        self.file_path = file_path

    def get_sheet_data(self, sheet_name: str) -> List[Dict[str, Any]]:
        """
        Load all data rows from *sheet_name*.

        Args:
            sheet_name: Exact name of the worksheet tab.

        Returns:
            List of dicts where each dict represents one data row.
            The first row of the sheet is treated as the header.

        Raises:
            FileNotFoundError: If the workbook file does not exist.
            KeyError: If the sheet name is not found in the workbook.
        """
        workbook = openpyxl.load_workbook(self.file_path, data_only=True)

        if sheet_name not in workbook.sheetnames:
            raise KeyError(
                f"Sheet '{sheet_name}' not found. "
                f"Available sheets: {workbook.sheetnames}"
            )

        sheet = workbook[sheet_name]
        rows = list(sheet.iter_rows(values_only=True))

        if not rows:
            return []

        headers = [str(h).strip() for h in rows[0]]
        data: List[Dict[str, Any]] = []

        for row in rows[1:]:
            # Skip completely empty rows
            if all(cell is None for cell in row):
                continue
            data.append(dict(zip(headers, row)))

        workbook.close()
        return data

    def get_column_data(self, sheet_name: str, column_name: str) -> List[Any]:
        """
        Convenience method – returns a single column's values.

        Args:
            sheet_name:  Worksheet tab name.
            column_name: Header name of the desired column.

        Returns:
            List of cell values for that column (skipping the header).
        """
        rows = self.get_sheet_data(sheet_name)
        return [row[column_name] for row in rows if column_name in row]
