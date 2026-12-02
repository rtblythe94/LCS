import sqlite3
import smtplib
import secrets
import string
from email.message import EmailMessage
import userInterface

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
                   patron_phone, email, address FROM users WHERE id = ?""", (patron_id,)).fetchone()
		return dict(row) if row else None
	
	## recover username 
	def find_username(self, email):
		if not email:
			return None
			
		with self.connect_database() as con:
			row = con.execute("SELECT id, username, email FROM users WHERE email = ?",
			(email.strip(),)).fetchone()
			return tuple(row) if row else None
		
	## update password	
	def update_password(self, new_pw, con_pw):
		if not self.active_user:
			return False
		if new_pw == con_pw:
			with self.connect_database() as con:
				cursor = con.execute("UPDATE users SET password = ? WHERE username = ?",
				(new_pw, self.active_user))
				con.commit()
				return cursor.rowcount > 0
		else:
			return
					
	## password recovery
	def find_password(self, email):
		if not email:
			return None		
		with self.connect_database() as con:
			row = con.execute("SELECT id, password, email FROM users WHERE email = ?",
			(email.strip(),)).fetchone()
			self.send_rec_email(email)
			
			return tuple(row) if row else None
		
	## send recovery email
	def send_rec_email(self, email):
			msg = EmailMessage()
			msg["Subject"] = "Password Recovery Request"
			msg["From"] =  "rtblythe94@gmail.com"
			msg["To"] = email
			msg.set_content(
				f"This is the LCS automated password recovery system. "
				f" Your Temporary Password is: {self.temp_rec_pw(email)}\n"
				f"Please login and change your password as soon as possible.")
			
			with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
				server.login("rtblythe94@gmail.com", "twua ecrv ywtd faei")
				server.send_message(msg)

		
	## sets new temp password
	def temp_rec_pw(self, email):
		temp_pw = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(12))
		with self.connect_database() as con:
			con.execute("""UPDATE users SET password = ? WHERE email = ? """,
			(temp_pw, email))
			con.commit()
		return temp_pw
		
		
	## update window opens where username, first name, last name, phone number, email or address can be altered
	def update_patron(self, patron_id, username, first_name, last_name, phone, email, address, user_type):
		with self.connect_database() as con:
			con.execute("""UPDATE users SET username = ?, first_name = ?, last_name = ?,
			patron_phone = ?, email = ?, address = ?, user_type = ? WHERE id = ? """,
			(username, first_name, last_name, phone, email, address, user_type, patron_id))
			con.commit()
	
	## delete patron or librarian from the LCS
	def delete_user(self, patron_id):
		with self.connect_database() as con:
			con.execute("DELETE FROM users WHERE id = ?", (patron_id,))
		
	## add user
	def add_user(self, username, first_name, last_name, phone, email, address, password, user_type):
		with self.connect_database() as con:
			con.execute(""" INSERT INTO users (username, first_name, last_name, patron_phone, email, address, password, user_type)
			VALUES (?, ?, ?, ?, ?, ?, ?, ?)""", (username, first_name, last_name, phone, email, address, password, user_type))
	## verify username/password combo exists
	def verify_login(self, username, password):
		with self.connect_database() as con:
			user = con.execute("SELECT * FROM users WHERE username = ? AND password = ?",
			(username, password)).fetchone()
		if user:
			## sets active_user to username provided
			self.active_user = user["username"]
			return dict(user)							
		return None

	## button for editing users popup window 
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
