import csv
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Font

with open("quotes_js.csv", "r", encoding="utf-8-sig", newline="") as file:
    quotes = list(csv.DictReader(file))

wb = Workbook()

ws_quotes = wb.active
ws_quotes.title = "Quotes"
ws_quotes.append(["text", "author", "tags", "page"])

for cell in ws_quotes[1]:
    cell.font = Font(bold=True)

for q in quotes:
    ws_quotes.append([
        q["text"],
        q["author"],
        q["tags"],
        int(q["page"]),
    ])

ws_quotes.column_dimensions["A"].width = 70
ws_quotes.column_dimensions["B"].width = 25
ws_quotes.column_dimensions["C"].width = 35
ws_quotes.column_dimensions["D"].width = 10
ws_quotes.auto_filter.ref = ws_quotes.dimensions

last_row = len(quotes) +1
unique_authors = len({q["author"] for q in quotes})
top_authors = Counter (q["author"] for q in quotes).most_common(5)

ws_summary = wb.create_sheet("summary")
ws_summary.append(["metric","value"]) 
ws_summary.append(["Total Quotes",f"=COUNTA(Quotes!A2:A{last_row})"]) 
ws_summary.append(["total Pages",f"=MAX(Quotes!D2:D{last_row})"]) 
ws_summary.append(["unique_authors",unique_authors]) 
ws_summary.append([""]) 
ws_summary.append(["Top 5 authors","quotes count"]) 

for idx,(author, _) in enumerate(top_authors,start=7):
    ws_summary.append([author,f"=COUNTIF(Quotes!$B$2:$B${last_row}, A{idx})"])

    for cell in ws_summary[1]:
        cell.font = Font(bold=True)
    for cell in ws_summary[6]:
        cell.font = Font(bold=True)

ws_summary.column_dimensions["A"].width = 28    
ws_summary.column_dimensions["B"].width = 16

wb.save("quotes.xlsx")
print("Saved quotes.xlsx Succesfully!")
