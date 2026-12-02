import sys
import user_services
import book_services

class AppController:
	##initialize
	def __init__(self, view):
		self.view = view
		self.patron_manager = user_services.ManagePatron()
		self.view.set_controller(self)
		self.pending_reset = False
		self.app_state = "login"   ##login
		self.history = []

	def run(self):
		self.navigate("login")    ##login
		self.view.mainloop()

	## login
	def login(self, username, password):
		user = self.patron_manager.verify_login(username, password)
		if user:
			self.history.clear()
			if self.pending_reset:
				self.pending_reset = False
				self.navigate("reset_password")
				return
				
			role = (user["user_type"]).strip().lower()
			if role  == "patron":
				self.navigate("patron_main")
			elif role  == "librarian":
				self.navigate("librarian_main")
			else:
				self.navigate("dual_usertype")
		else:
			self.view.error_popup("Invalid username or password.")

	## logout
	def logout(self):
		self.history.clear()
		self.navigate("login")

	## button call to change app_state
	def navigate(self, new_state):
		self.app_state = new_state
		self.history.append(new_state)
		self.view.switchUI(new_state)

	## pop 1 from history to return to previous page on stack only if previous page exists
	def return_page(self):
		if len(self.history) > 1:
			self.history.pop()
			previous_page = self.history[-1]
			self.app_state = previous_page
			self.view.switchUI(previous_page)
		elif self.app_state == "reset_password":
			self.logout()

	## send user query to user_services
	def search_patrons(self, query):
		results = self.patron_manager.search_patrons(query)

		if len(results) <=1:
			self.view.error_popup("User not found.")
			return
		self.view.update_patron_table(results)
	##
	def change_pw(self, new_pw, con_pw):
		if not new_pw or not con_pw:
			self.view.error_popup("Password fields cannot be empty.")
			return
		if new_pw != con_pw:
			self.view.error_popup("Passwords no not match.")
		if self.patron_manager.update_password(new_pw, con_pw):
			self.view.error_popup("Password updated successfully.")
			self.navigate("login")
		else:
			self.view.error_popup("Failed to update password.")
			
	##
	def recover_username(self, email):
		result = self.patron_manager.find_username(email)
		if result:
			username = result[1]
			self.view.error_popup(f"Your username is: {username}")
		else:
			self.view.error_popup("No account found with that email address.")

	##
	def recover_password(self, email):
			results = self.patron_manager.find_password(email)
			if not results:
				self.view.error_popup("User not found.")
			else:
				self.view.error_popup("Email successfully sent.")
				self.pending_reset = True
				
	## save data before closing app
	def exit_app(self):
		self.view.destroy()
