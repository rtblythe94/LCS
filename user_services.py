<<<<<<< HEAD
import sqlite3

class ManagePatron:
	## declare TABLE_HEADERS global variable
	TABLE_HEADERS = ["ID", "Username", "First Name", "Last Name", "Phone", "Email"]
	## load and init ManagePatron class with data from users.csv
	def __init__(self, filepath="users.db"):
		self.filepath = filepath
		self.active_user = None
			
	def search_patrons(self, query):
		## search database for patron names
		search_term = f"%{query.strip()}%"
		with self.connect_database() as con:
			results = con.execute("SELECT id, username, first_name, last_name, patron_phone, email FROM users WHERE username LIKE ?",
			(search_term,)).fetchall()
			rows = [list(row) for row in results]
			return [self.TABLE_HEADERS] + rows

	def get_patron(self, patron_id):
		with self.connect_database() as con:
			row = con.execute("""SELECT id, username, first_name, last_name,
                   patron_phone, emailFROM usersWHERE id = ?""", (patron_id,)).fetchone()
		return dict(row) if row else None

	def find_username(self, email):
		if not email:
			return None
			
		with self.connect_database() as con:
			row = con.execute("SELECT id, username, email FROM users WHERE email = ?",
			(email.strip(),)).fetchone()
			return tuple(row) if row else None
			
	def find_password(self, email):
		if not email:
			return None
			
		with self.connect_database() as con:
			row = con.execute("SELECT id, password, email FROM users WHERE email = ?",
			(email.strip(),)).fetchone()
			return tuple(row) if row else None
			
	def update_patron(self, patron_id, username, first_name, last_name, phone, email):
		with self.connect_database() as con:
			con.execute("""UPDATE users SET username = ?, first_name = ?, last_name = ?,
			patron_phone = ?, email = ? WHERE id = ? """,
			(username, first_name, last_name, phone, email, patron_id))
			con.commit()

	def verify_login(self, username, password):
		with self.connect_database() as con:
			user = con.execute("SELECT * FROM users WHERE username = ? AND password = ?",
			(username, password)).fetchone()
		if user:
			self.active_user = user["username"]
			return dict(user)							
		return None

	def edit_patron_popup(self, patron_id):
		patron = self.controller.patron_manager.get_patron(patron_id)
		if patron is None:
			self.error_popup("Patron not found.")
			return

		popup = ctk.CTkToplevel(self)
		popup.title("Edit Patron")
		popup.geometry("400x450")
		popup.resizable(False, False)

		popup.grab_set()

		ctk.CTkLabel(popup,text="Edit Patron Details",font=("Times New Roman", 24, "bold")).pack(pady=15)

		fields = {}

		field_data = [
			("Username", "username"),
			("First Name", "first_name"),
			("Last Name", "last_name"),
			("Phone", "patron_phone"),
			("Email", "email")]

		for label, key in field_data:
			ctk.CTkLabel(popup, text=label, font=("Times New Roman", 14)).pack(pady=(5, 0))
			entry = ctk.CTkEntry(popup, width=250)
			entry.insert(0, str(patron[key] or ""))
			entry.pack(pady=5)
			fields[key] = entry

	def save_changes():
		self.controller.patron_manager.update_patron(patron_id,fields["username"].get().strip(),fields["first_name"].get().strip(),
		fields["last_name"].get().strip(),fields["patron_phone"].get().strip(),fields["email"].get().strip())
		popup.destroy()
		self.controller.search_patrons("")

		ctk.CTkButton(popup,text="Save Changes",command=save_changes).pack(pady=20)
		
	def connect_database(self):
		## open user database
		users = sqlite3.connect(self.filepath)
		users.row_factory = sqlite3.Row
		return users
					
	def get_all_users(self):
		with self.connect_database() as con:
			cursor = con.execute("SELECT * FROM users")
			return cursor.fetchall()
		
	def get_active_user(self):
		## query active user
		return self.active_user
=======
import sqlite3
import controller

class ManagePatron:
	## load and init ManagePatron class with data from users.csv
	def __init__(self, filepath="users.db"):
		self.filepath = filepath
		self.active_user = None
			
	def search_patrons(self, query):
		## search database for patron names
		search_term = f"%{query.strip()}%"
		with self.connect_database() as con:
			results = con.execute("SELECT id, username, first_name, last_name, patron_phone, email FROM users WHERE username LIKE ?",
			(search_term,)).fetchall()
			return [tuple(row) for row in results]
		
##	def add_patron
	
##	def update_phone_number
	
##	def update_patron_address
	
##	def update_patron_email
	
##	def delete_patron

	def verify_login(self, username, password):
		with self.connect_database() as con:
			user = con.execute("SELECT * FROM users WHERE username = ? AND password = ?",
			(username, password)).fetchone()
		if user:
			self.active_user = user["username"]
			return dict(user)	
						
		return None
		
	def connect_database(self):
		## open user database
		users = sqlite3.connect("users.db")
		users.row_factory = sqlite3.Row
		return users
			
	##def recover_pw(self):

	##def recover_un(self):
					
	def get_all_users(self):
		with self.connect_database() as con:
			cursor = con.execute("SELECT * FROM users")
			return cursor.fetchall()
		
	def get_active_user(self):
		## query active user
		return self.active_user
		
if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
>>>>>>> fcdce1ac9ec5b02c6f38c5300e6215403c926db3
