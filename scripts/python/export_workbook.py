from pathlib import Path
from openpyxl import load_workbook
from tabulate import tabulate
from html import escape

# Define the source and output directory
source = Path("workbook/ITGC_Test_book.xlsx")
output = Path("docs/workbook")
output.mkdir(parents=True, exist_ok=True)

workbook = load_workbook(source, data_only=True)
formulas = load_workbook(source, data_only=False)

# Format cell values for Markdown
def format_cell(cell):
    value = cell.value

    if value is None:
        return ""

    if isinstance(value, (int, float)) and "%" in cell.number_format:
        value = f"{value:.0%}"

    return escape(str(value), quote=False).replace("|", "\\|").replace("\n", "<br>")

# Check that calculated formula results exist
for sheet in formulas.worksheets:
    for row in sheet.iter_rows():
        for cell in row:
            if cell.data_type == "f":
                if workbook[sheet.title][cell.coordinate].value is None:
                    raise ValueError(f"Missing formula result: {sheet.title} {cell.coordinate}")

# Convert each worksheet
for sheet in workbook.worksheets:

    title = format_cell(sheet["A1"])
    description = format_cell(sheet["A2"])
    headers = [format_cell(cell) for cell in sheet[4]]

    while headers and not headers[-1]:
        headers.pop()

    rows = []
    notes = []

    for row in sheet.iter_rows(min_row=5, max_col=len(headers)):
        values = [format_cell(cell) for cell in row]

        if not any(values):
            continue

        if sheet.title == "Dashboard" and values[0] and not any(values[1:]):
            notes.append(values[0])
        else:
            rows.append(values)

    markdown = f"# {title or sheet.title}\n\n{description}\n\n"

    # Preserve identifying columns in each table
    key_columns = [0]

    if sheet.title == "Automated Tests":
        key_columns.append(headers.index("Evidence ID"))

    remaining = [i for i in range(len(headers)) if i not in key_columns]
    chunk_size = 7 - len(key_columns)

    # Split wide tables
    for start in range(0, len(remaining), chunk_size):
        columns = key_columns + remaining[start:start + chunk_size]

        markdown += tabulate(
            [[row[i] for i in columns] for row in rows],
            headers=[headers[i] for i in columns],
            tablefmt="github",
            disable_numparse=True
        ) + "\n\n"

    if notes:
        markdown += "\n".join(notes) + "\n"

    # Generate the output filename
    filename = sheet.title.lower().replace(" ", "-")

    if sheet.title == "RCM":
        filename = "risk-and-control-matrix"

    (output / f"{filename}.md").write_text(markdown.rstrip() + "\n", encoding="utf-8")

    print(f"Created {filename}.md")
