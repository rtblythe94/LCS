import sys
import user_services
import book_services
from patron_systems import PatronActionService, PatronActionError

class AppController:
	##initialize
	def __init__(self, view):
		self.view = view
		self.patron_manager = user_services.ManagePatron()
		self.patron_actions = PatronActionService()
		self.view.set_controller(self)
		self.app_state = "login"
		self.history = []
				
	def run(self):
		self.navigate("login")
		self.view.mainloop()
	
	## login	
	def login(self, username, password):
		user = self.patron_manager.verify_login(username, password)
		if user:
			self.history.clear()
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

	## send user query to user_services
	def search_patrons(self, query):
		results = self.patron_manager.search_patrons(query)
		
		if len(results) <=1:
			self.view.error_popup("User not found.")
			return
		self.view.update_patron_table(results)

	##
	def recover_username(self, email):
		result = self.patron_manager.find_username(email)
		if result:
			username = result[1]
			self.view.error_popup(f"Your username is: {username}")
		else:
			self.view.error_popup("No accoutn found with that email address.")
			
	##
	def recover_password(self, email):
			results = self.patron_manager.find_password(email)
			if not results:
				self.view.error_popup("User not found.")
			else:
				print(email)
				
	def view_patron(self, row):
		print("Viewing patron:", row)

	def edit_user(self, row):
		print("Editing patron:", row)

	def delete_user(self, row):
		print("Deleting patron:", row)	
	
	def get_unpaid_fines(self):
		return self.patron_actions.get_unpaid_fines(
			self.patron_manager.get_active_user()
		)

	def pay_fine(self, fine_id):
		try:
			self.patron_actions.pay_fine(
				self.patron_manager.get_active_user(), fine_id
			)
			self.view.error_popup("Payment recorded successfully.")
			self.navigate("pay_fines")
		except PatronActionError as exc:
			self.view.error_popup(str(exc))

	def search_available_books(self, query):
		try:
			return self.patron_actions.available_books(query)
		except PatronActionError as exc:
			self.view.error_popup(str(exc))
			return []

	def place_book_hold(self, title):
		try:
			held = self.patron_actions.place_hold(
				self.patron_manager.get_active_user(), title
			)
			self.view.error_popup(f"Your hold for '{held}' was placed.")
			self.navigate("book_catalog")
		except PatronActionError as exc:
			self.view.error_popup(str(exc))

	def view_my_holds(self):
		holds = self.patron_actions.get_active_holds(
			self.patron_manager.get_active_user()
		)
		if not holds:
			self.view.error_popup("You do not have any active holds.")
		else:
			details = "\n".join(
				f"{h['id']}: {h['book_title']}" for h in holds
			)
			self.view.error_popup("Your active holds:\n" + details)

	## save data before closing app
	def exit_app(self):
		self.view.destroy()
