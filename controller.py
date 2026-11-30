<<<<<<< HEAD
import sys
import user_services
import book_services

class AppController:
	##initialize
	def __init__(self, view):
		self.view = view
		self.patron_manager = user_services.ManagePatron()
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
				
	## save data before closing app
	def exit_app(self):
		self.view.destroy()
=======
import sys
import user_services
import book_services

class AppController:
	##initialize
	def __init__(self, view):
		self.view = view
		self.view.set_controller(self)
		self.app_state = "login"
		self.patron_manager = user_services.ManagePatron()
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
		
		if not results:
			self.view.error_popup("No match found")
		else:
			print(query)
	
	## save data before closing app
	def exit_app(self):
		self.view.destroy()
		
if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
>>>>>>> fcdce1ac9ec5b02c6f38c5300e6215403c926db3
