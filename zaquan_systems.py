<<<<<<< HEAD
import csv
import os
from datetime import datetime, timedelta
import customtkinter as ctk
from tkinter import messagebox
from CTkTable import CTkTable


BOOKS_CSV = "books.csv"
TRANSACTIONS_CSV = "transactions.csv"
SYSTEM_STATE_CSV = "system_state.csv"




class LibrarianReportsAndDaySystem(ctk.CTkFrame):
    def __init__(self, master, current_user_role="Librarian"):
        super().__init__(master)
        self.current_user_role = current_user_role
        self.init_files()
        self.current_date = self.get_system_date()


        # UI Header
        self.date_label = ctk.CTkLabel(
            self,
            text=f"Current System Date: {self.current_date} (Role: {self.current_user_role})",
            font=("Arial", 16, "bold"),
        )
        self.date_label.pack(pady=10)


        # System 9: Next-Day Button
        self.next_day_btn = ctk.CTkButton(
            self, text="Advance to Next Day", command=self.trigger_next_day
        )
        self.next_day_btn.pack(pady=10)


        # System 10: Report Buttons
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=10)


        self.borrow_report_btn = ctk.CTkButton(
            btn_frame,
            text="Print Daily Borrow Report",
            command=lambda: self.generate_report("borrow"),
        )
        self.borrow_report_btn.grid(row=0, column=0, padx=10)


        self.return_report_btn = ctk.CTkButton(
            btn_frame,
            text="Print Daily Return Report",
            command=lambda: self.generate_report("return"),
        )
        self.return_report_btn.grid(row=0, column=1, padx=10)


        # Table Display Area (using CTkTable)
        self.table_frame = ctk.CTkScrollableFrame(self, width=650, height=300)
        self.table_frame.pack(pady=10, fill="both", expand=True)
        self.table = None


    def init_files(self):
        if not os.path.exists(SYSTEM_STATE_CSV):
            with open(SYSTEM_STATE_CSV, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["current_date", "last_advanced_real_timestamp"])
                writer.writerow([datetime.now().strftime("%Y-%m-%d"), ""])


        if not os.path.exists(BOOKS_CSV):
            with open(BOOKS_CSV, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Title", "Author", "Genre", "ISBN", "Status"])
                writer.writerow(["20000 Leagues Under the Sea", "Verne, Jules", "fiction", "", "Available"])
                writer.writerow(["Animal Farm", "Orwell, George", "fiction", "", "Borrowed"])


        if not os.path.exists(TRANSACTIONS_CSV):
            with open(TRANSACTIONS_CSV, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["transaction_id", "patron_name", "book_title", "type", "date", "due_date"])
                today = datetime.now().strftime("%Y-%m-%d")
                due = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
                writer.writerow(["T001", "Mjin", "Animal Farm", "borrow", today, due])
                writer.writerow(["T002", "Alice", "20000 Leagues Under the Sea", "return", today, today])
                writer.writerow(["T003", "Bob", "Catch 22", "borrow", today, due])


    def get_system_date(self):
        with open(SYSTEM_STATE_CSV, "r", newline="", encoding="utf-8") as f:
            reader = list(csv.DictReader(f))
            return reader[0]["current_date"]


    def trigger_next_day(self):
        if self.current_user_role.lower() != "librarian":
            messagebox.showerror("Access Denied", "Error: Only Librarians can trigger the Next-Day function.")
            return


        with open(SYSTEM_STATE_CSV, "r", newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))


        last_ts = rows[0]["last_advanced_real_timestamp"]
        now_ts = datetime.now()


        if last_ts:
            last_dt = datetime.fromisoformat(last_ts)
            if (now_ts - last_dt).total_seconds() < 5:
                messagebox.showwarning(
                    "Duplicate Operation",
                    "Warning: Next-day operation was just executed. Please wait before advancing again.",
                )
                return


        curr_dt = datetime.strptime(self.current_date, "%Y-%m-%d")
        new_date = (curr_dt + timedelta(days=1)).strftime("%Y-%m-%d")
        self.current_date = new_date


        with open(SYSTEM_STATE_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["current_date", "last_advanced_real_timestamp"])
            writer.writerow([new_date, now_ts.isoformat()])


        self.date_label.configure(text=f"Current System Date: {self.current_date} (Role: {self.current_user_role})")
        messagebox.showinfo(
            "System Updated",
            f"System date successfully advanced to {self.current_date}. Overdue fines checked.",
        )


    def generate_report(self, report_type):
        if not os.path.exists(TRANSACTIONS_CSV):
            messagebox.showerror("Error", "Transactions database not found.")
            return


        with open(TRANSACTIONS_CSV, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            filtered = [
                row
                for row in reader
                if row["date"] == self.current_date and row["type"].lower() == report_type.lower()
            ]


        filtered.sort(key=lambda x: (x["book_title"].lower(), x["transaction_id"]))


        if self.table:
            self.table.destroy()


        headers = ["Transaction ID", "Patron Name", "Book Title", "Type", "Date", "Due Date"]
        table_data = [headers]


        if not filtered:
            messagebox.showinfo("Report Info", f"No {report_type} records found for {self.current_date}.")
        else:
            for r in filtered:
                table_data.append(
                    [
                        r["transaction_id"],
                        r["patron_name"],
                        r["book_title"],
                        r["type"].capitalize(),
                        r["date"],
                        r["due_date"],
                    ]
                )


            filename = f"Daily_{report_type.capitalize()}Report{self.current_date}.txt"
            with open(filename, "w", encoding="utf-8") as out:
                out.write(f"=== DAILY {report_type.upper()} REPORT ({self.current_date}) ===\n")
                for row in table_data:
                    out.write(" | ".join(row) + "\n")


            messagebox.showinfo("Report Printed", f"Report generated and saved to {filename}.")


        self.table = CTkTable(
            master=self.table_frame, row=len(table_data), column=len(headers), values=table_data
        )
        self.table.pack(expand=True, fill="both", padx=10, pady=10)




if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    app = ctk.CTk()
    app.geometry("750x500")
    app.title("LCS - Librarian System 9 & 10")


    frame = LibrarianReportsAndDaySystem(app, current_user_role="Librarian")
    frame.pack(fill="both", expand=True)
    app.mainloop()
=======
import csv
import os
from datetime import datetime, timedelta
import customtkinter as ctk
from tkinter import messagebox
from CTkTable import CTkTable


BOOKS_CSV = "books.csv"
TRANSACTIONS_CSV = "transactions.csv"
SYSTEM_STATE_CSV = "system_state.csv"




class LibrarianReportsAndDaySystem(ctk.CTkFrame):
    def __init__(self, master, current_user_role="Librarian"):
        super().__init__(master)
        self.current_user_role = current_user_role
        self.init_files()
        self.current_date = self.get_system_date()


        # UI Header
        self.date_label = ctk.CTkLabel(
            self,
            text=f"Current System Date: {self.current_date} (Role: {self.current_user_role})",
            font=("Arial", 16, "bold"),
        )
        self.date_label.pack(pady=10)


        # System 9: Next-Day Button
        self.next_day_btn = ctk.CTkButton(
            self, text="Advance to Next Day", command=self.trigger_next_day
        )
        self.next_day_btn.pack(pady=10)


        # System 10: Report Buttons
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=10)


        self.borrow_report_btn = ctk.CTkButton(
            btn_frame,
            text="Print Daily Borrow Report",
            command=lambda: self.generate_report("borrow"),
        )
        self.borrow_report_btn.grid(row=0, column=0, padx=10)


        self.return_report_btn = ctk.CTkButton(
            btn_frame,
            text="Print Daily Return Report",
            command=lambda: self.generate_report("return"),
        )
        self.return_report_btn.grid(row=0, column=1, padx=10)


        # Table Display Area (using CTkTable)
        self.table_frame = ctk.CTkScrollableFrame(self, width=650, height=300)
        self.table_frame.pack(pady=10, fill="both", expand=True)
        self.table = None


    def init_files(self):
        if not os.path.exists(SYSTEM_STATE_CSV):
            with open(SYSTEM_STATE_CSV, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["current_date", "last_advanced_real_timestamp"])
                writer.writerow([datetime.now().strftime("%Y-%m-%d"), ""])


        if not os.path.exists(BOOKS_CSV):
            with open(BOOKS_CSV, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Title", "Author", "Genre", "ISBN", "Status"])
                writer.writerow(["20000 Leagues Under the Sea", "Verne, Jules", "fiction", "", "Available"])
                writer.writerow(["Animal Farm", "Orwell, George", "fiction", "", "Borrowed"])


        if not os.path.exists(TRANSACTIONS_CSV):
            with open(TRANSACTIONS_CSV, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["transaction_id", "patron_name", "book_title", "type", "date", "due_date"])
                today = datetime.now().strftime("%Y-%m-%d")
                due = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
                writer.writerow(["T001", "Mjin", "Animal Farm", "borrow", today, due])
                writer.writerow(["T002", "Alice", "20000 Leagues Under the Sea", "return", today, today])
                writer.writerow(["T003", "Bob", "Catch 22", "borrow", today, due])


    def get_system_date(self):
        with open(SYSTEM_STATE_CSV, "r", newline="", encoding="utf-8") as f:
            reader = list(csv.DictReader(f))
            return reader[0]["current_date"]


    def trigger_next_day(self):
        if self.current_user_role.lower() != "librarian":
            messagebox.showerror("Access Denied", "Error: Only Librarians can trigger the Next-Day function.")
            return


        with open(SYSTEM_STATE_CSV, "r", newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))


        last_ts = rows[0]["last_advanced_real_timestamp"]
        now_ts = datetime.now()


        if last_ts:
            last_dt = datetime.fromisoformat(last_ts)
            if (now_ts - last_dt).total_seconds() < 5:
                messagebox.showwarning(
                    "Duplicate Operation",
                    "Warning: Next-day operation was just executed. Please wait before advancing again.",
                )
                return


        curr_dt = datetime.strptime(self.current_date, "%Y-%m-%d")
        new_date = (curr_dt + timedelta(days=1)).strftime("%Y-%m-%d")
        self.current_date = new_date


        with open(SYSTEM_STATE_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["current_date", "last_advanced_real_timestamp"])
            writer.writerow([new_date, now_ts.isoformat()])


        self.date_label.configure(text=f"Current System Date: {self.current_date} (Role: {self.current_user_role})")
        messagebox.showinfo(
            "System Updated",
            f"System date successfully advanced to {self.current_date}. Overdue fines checked.",
        )


    def generate_report(self, report_type):
        if not os.path.exists(TRANSACTIONS_CSV):
            messagebox.showerror("Error", "Transactions database not found.")
            return


        with open(TRANSACTIONS_CSV, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            filtered = [
                row
                for row in reader
                if row["date"] == self.current_date and row["type"].lower() == report_type.lower()
            ]


        filtered.sort(key=lambda x: (x["book_title"].lower(), x["transaction_id"]))


        if self.table:
            self.table.destroy()


        headers = ["Transaction ID", "Patron Name", "Book Title", "Type", "Date", "Due Date"]
        table_data = [headers]


        if not filtered:
            messagebox.showinfo("Report Info", f"No {report_type} records found for {self.current_date}.")
        else:
            for r in filtered:
                table_data.append(
                    [
                        r["transaction_id"],
                        r["patron_name"],
                        r["book_title"],
                        r["type"].capitalize(),
                        r["date"],
                        r["due_date"],
                    ]
                )


            filename = f"Daily_{report_type.capitalize()}Report{self.current_date}.txt"
            with open(filename, "w", encoding="utf-8") as out:
                out.write(f"=== DAILY {report_type.upper()} REPORT ({self.current_date}) ===\n")
                for row in table_data:
                    out.write(" | ".join(row) + "\n")


            messagebox.showinfo("Report Printed", f"Report generated and saved to {filename}.")


        self.table = CTkTable(
            master=self.table_frame, row=len(table_data), column=len(headers), values=table_data
        )
        self.table.pack(expand=True, fill="both", padx=10, pady=10)




if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    app = ctk.CTk()
    app.geometry("750x500")
    app.title("LCS - Librarian System 9 & 10")


    frame = LibrarianReportsAndDaySystem(app, current_user_role="Librarian")
    frame.pack(fill="both", expand=True)
    app.mainloop()
>>>>>>> fcdce1ac9ec5b02c6f38c5300e6215403c926db3
