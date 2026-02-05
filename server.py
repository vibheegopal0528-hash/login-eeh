from flask import Flask, render_template, request
from openpyxl import Workbook, load_workbook
import os
from datetime import datetime

app = Flask(__name__)

EXCEL_FILE = "employee_logins.xlsx"

# Create Excel file if not exists
if not os.path.exists(EXCEL_FILE):
    wb = Workbook()
    ws = wb.active
    ws.append(["Username", "Password", "Date", "Time"])
    wb.save(EXCEL_FILE)

@app.route("/", methods=["GET", "POST"])
def office_login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
        now = datetime.now()

        ws.append([
            username,
            password,
            now.strftime("%d-%m-%Y"),
            now.strftime("%H:%M:%S")
        ])
        wb.save(EXCEL_FILE)

        return "<h2>Login recorded successfully</h2>"

    return render_template("office_login.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

