<<<<<<< HEAD
from PIL import Image
from CTkTable import CTkTable
import customtkinter as ctk
import tkinter as tk
import user_services

class ManageUserInterface(ctk.CTk):
	def __init__(self):
		### initialize window on app start
		super().__init__()
		self.after(100, lambda: self.wm_state("zoomed"))
		self.controller = None
		self.title("LCS")
		##self.geometry("600x780")
		self.configure(fg_color="#FFFFFF")
		
		
		## initialize table configurations
		self.patron_table = None
		self.table_scroll_frame = None
		self.selected_row = None

	### pass the controller
	def set_controller(self, controller):
		self.controller = controller
		
	def switchUI(self, page):
		#clear old widgets before refreshing window
		self.clear_window()
		
		##create widget container that centers packed widgets 
		widget_container = ctk.CTkFrame(master=self, fg_color="transparent", width=540, height = 780)
		widget_container.place(relx=0.5, rely=0.5, anchor="center")
						
		### button grid for each page handled with match statement
		match page:
			
####################################################################################
############## login page ##########################################################
####################################################################################
			case "login":
				self.create_title(widget_container)
				open_book = ctk.CTkImage(
					Image.open("loginOpenBook.jpg"),
					size=(200,150)
					)
				open_book_label = ctk.CTkLabel(master=widget_container, image=open_book, text='')
				open_book_label.pack()
				
				## username text box
				text = "username"
				username_box = self.login_bar(text, widget_container)
				username_box.pack(pady=5)
				
				## password text box
				text = "password"
				password_box = self.login_bar(text, widget_container)
				password_box.pack(pady=5)
											
				##create login button
				##pack buttons to widget container
				self.login = self.custom_button(text = "login", master_container=widget_container, command=lambda: self.controller.login(username_box.get().strip(), password_box.get()))
				self.login.pack(pady=10)
						
				##pin exit button to bottom-right
				exit_button = self.custom_button(text="exit", master_container=self, command=self.controller.exit_app)
				exit_button.place(relx=1.0,rely=1.0,anchor="se",x=-10,y=-10)
					
				## account recovery button on login screen

				recovery_button = ctk.CTkButton(
					master=widget_container,
					width=180,
					height=30,
					text="Having trouble signing in?",
					font = ("Times New Roman", 14, "bold"),
					fg_color = "#ffffff",
					hover_color = "#2980b9",
					text_color = "#3f48cc",
					border_width = 3,
					border_color = "#ffffff",
					command=lambda: self.controller.navigate("recovery"))
				recovery_button.pack()
				
####################################################################################
############## patron main menu ####################################################
####################################################################################											
			case "patron_main":
				##create title widget
				self.create_title(widget_container)
				self.create_header("Welcome: " + str(self.controller.patron_manager.get_active_user()))
								
				##create image, then pack on top
				open_book = ctk.CTkImage(
					Image.open("loginOpenBook.jpg"),
					size=(200,150)
					)
				open_book_label = ctk.CTkLabel(master=widget_container, image=open_book, text='')
				open_book_label.pack()
								
				##create buttons
				##pack buttons to widget container
				self.button2 = self.custom_button(text = "Return Book", master_container=widget_container, command=lambda: self.controller.navigate("return_book"))
				self.button2.pack(pady=10)
				self.button1 = self.custom_button(text = "Book Catalog", master_container=widget_container, command=lambda: self.controller.navigate("book_catalog"))
				self.button1.pack(pady=10)
				self.button3 = self.custom_button(text="Pay Fines", master_container=widget_container, command=lambda: self.controller.navigate("pay_fines"))
				self.button3.pack(pady=10)
				
				##pin logout button to bottom-right
				logout_button = self.custom_button(text="Logout", master_container=self, command=self.controller.logout)
				logout_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## book catalog page ###################################################
####################################################################################					
			case "book_catalog":
				##create header
				self.create_header("Book Catalog")
														
				##pin return button to bottom-right
				logout_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				logout_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				

				## create book dropdown
				option_list = ["hold book","borrow book"]
				book_dropdown = self.create_dropdown(option_list, widget_container, text="-- select action --")
	
				## insert button for accepting dropdown selection
				self.dropdown_accept = self.custom_button(text = "accept", master_container=widget_container)
				self.dropdown_accept.pack(pady=10)
			
				
####################################################################################
############## librarian main page #################################################
####################################################################################	
			case "librarian_main":
					##create title widget
				self.create_title(widget_container)
				self.create_header("Welcome: " + str(self.controller.patron_manager.get_active_user()))
								
				##create image, then pack on top
				open_book = ctk.CTkImage(
					Image.open("loginOpenBook.jpg"),
					size=(200,150)
					)
				open_book_label = ctk.CTkLabel(master=widget_container, image=open_book, text='')
				open_book_label.pack()
								
				##create buttons
				##pack buttons to widget container
				self.managebooks_button = self.custom_button(text = "Manage Books", master_container=widget_container, command=lambda: self.controller.navigate("manage_books"))
				self.managebooks_button.pack(pady=10)
				self.managebooks_patrons = self.custom_button(text = "Manage Patrons", master_container=widget_container, command=lambda: self.controller.navigate("manage_patrons"))
				self.managebooks_patrons.pack(pady=10)
				self.createreports_button = self.custom_button(text="Create Reports", master_container=widget_container, command=lambda: self.controller.navigate("create_reports"))
				self.createreports_button.pack(pady=10)
				self.endDay_button = self.custom_button(text="End Day", master_container=widget_container, command=lambda: self.controller.navigate("end_day"))
				self.endDay_button.pack(pady=10)
								
				##pin logout button to bottom-right
				logout_button = self.custom_button(text="Logout", master_container=self, command=self.controller.logout)
				logout_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## book management page ################################################
####################################################################################									
			case "manage_books":
					##create title widget
				self.create_title(widget_container)
				self.create_header("Manage Books")
								
				# Ricardo System 3: in-page book management
				from ricardo_pages import render_book_management
				render_book_management(self, widget_container)

				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## patron management page ##############################################
####################################################################################	
			case "manage_patrons":
				##create title widget
				self.create_title(widget_container)
				self.create_header("Manage Patrons")
				
				self.create_table_frame(widget_container)
				self.search_bar(widget_container)

				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
								
####################################################################################
############## create reports ######################################################
####################################################################################									
			case "create_reports":
					##create title widget
				self.create_title(widget_container)
				self.create_header("Create Reports")
								
				
				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)	
									
####################################################################################
############## end day #############################################################
####################################################################################									
			case "end_day":
					##create title widget
				self.create_title(widget_container)
				self.create_header("End Day")
								

				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)		
						
####################################################################################
############## move book page ######################################################
####################################################################################	
			case "move_book":
				##create header
				self.create_title(widget_container)
				self.create_header("Move Books")
								
				## pack accordian table
				option_list = ["economics","fiction","history","mathematics", "non-fiction", "philosophy", "science", "hold shelf"]
				
				## create book dropdown

				book_dropdown = self.create_dropdown(option_list, widget_container, text="-- select shelf move destination --")
	
				## insert button for accepting dropdown selection
				self.dropdown_accept = self.custom_button(text = "move book", master_container=widget_container)
				self.dropdown_accept.pack(pady=10)
				
				
				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## book return #########################################################
####################################################################################					
			case "return_book":
				##create header
				self.create_title(widget_container)
				self.create_header("Return Book")
								
														
				##pin return button to bottom-right
				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## patron & librarian user #############################################
####################################################################################	
			case "dual_usertype":
				##create title widget
				self.create_title(widget_container)
				self.create_header("Welcome: " + str(self.controller.patron_manager.get_active_user()))
								
				##create image, then pack on top
				open_book = ctk.CTkImage(Image.open("loginOpenBook.jpg"),size=(200,150))
				open_book_label = ctk.CTkLabel(master=widget_container, image=open_book, text='')
				open_book_label.pack()
								
				##create buttons
				##pack buttons to widget container
				self.button2 = self.custom_button(text = "Return Book", master_container=widget_container, command=lambda: self.controller.navigate("return_book"))
				self.button2.pack(pady=10)
				self.button1 = self.custom_button(text = "Book Catalog", master_container=widget_container, command=lambda: self.controller.navigate("book_catalog"))
				self.button1.pack(pady=10)
				self.button3 = self.custom_button(text="Pay Fines", master_container=widget_container, command=lambda: self.controller.navigate("pay_fines"))
				self.button3.pack(pady=10)

				##create buttons
				##pack buttons to widget container
				self.managebooks_button = self.custom_button(text = "Manage Books", master_container=widget_container, command=lambda: self.controller.navigate("manage_books"))
				self.managebooks_button.pack(pady=10)
				self.managebooks_patrons = self.custom_button(text = "Manage Patrons", master_container=widget_container, command=lambda: self.controller.navigate("manage_patrons"))
				self.managebooks_patrons.pack(pady=10)
				self.createreports_button = self.custom_button(text="Create Reports", master_container=widget_container, command=lambda: self.controller.navigate("create_reports"))
				self.createreports_button.pack(pady=10)
				self.endDay_button = self.custom_button(text="End Day", master_container=widget_container, command=lambda: self.controller.navigate("end_day"))
				self.endDay_button.pack(pady=10)
								
				##pin logout button to bottom-right
				logout_button = self.custom_button(text="Logout", master_container=self, command=self.controller.logout)
				logout_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
					
####################################################################################
############## pay fines ###########################################################
####################################################################################					
			case "pay_fines":
				##create header
				self.create_title(widget_container)
				self.create_header("Pay Fines")
								
														
				##pin return button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)		
				
####################################################################################
############## recover email/password pages ########################################
####################################################################################	
			case "recovery":			
				##pin logout button to bottom-right
				self.create_header("Account Recovery")
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
				forgot_password = self.custom_button(text="Forgot Password", master_container=widget_container, command=lambda: self.controller.navigate("password_rec"))
				forgot_password.pack(pady=10)
				
				forgot_username = self.custom_button(text="Forgot Username", master_container=widget_container, command=lambda: self.controller.navigate("username_rec"))
				forgot_username.pack(pady=10)
				
			case "password_rec":
				self.create_header("Password Recovery")
				self.recovery_message(master_container=widget_container)

				email_box = self.text_bar(master_container=widget_container, placeholder="Email addres")
				emal_box.pack(pady=10)
				recovery_button = self.custom_button(text="Recover Password", master_container=widget_container, command=lambda: self.controller.recover_password(email_box.get()))
				recovery_button.pack(pady=10)
				
				##pin return button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
								
			case "username_rec":
				self.create_header("Username Recovery")
				self.recovery_message(master_container=widget_container)

				text = "Email address"
				username_box = self.search_bar(widget_container, text)
				username_box.pack(pady=5)
				
				##pin return button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)		
								
####################################################################################
####################################################################################
############## table methods #######################################################
####################################################################################
####################################################################################	
		
	## table generator
	def display_table(self, headers, rows):
		self.selected_row = None
		table_data = [headers] + rows

		# Clear old tables
		if self.patron_table is not None:
			self.patron_table.destroy()

		# Create table
		self.patron_table = CTkTable(master=self.table_scroll_frame, row=len(table_data), column=len(headers),
        values=table_data, header_color="#3f48cc", text_color="#000000", hover_color="#ffef00")

		## bind clicks to each cell
		for row in range(1, len(table_data)):
			for column in range(len(headers)):
				self.patron_table.frame[row, column].configure(
				command=lambda r=row: self.select_patron_row(r))
		
		## bind right-click to every cell
		for row in range(1, len(table_data)):
			for column in range(len(headers)):
				self.patron_table.frame[row, column].bind("<Button-3>", lambda event, r=row: self.context_menu(event, r))	
				
		## change custom column widths for each column
		column_width = [60, 90, 90, 90, 130, 170]
		for column, width in enumerate(column_width):
			for row in range(len(table_data)):
				self.patron_table.frame[row, column].configure(width=width)
				
		## change table header text to white
		for column in range(len(headers)):
			self.patron_table.frame[0,column].configure(
				text_color="#ffffff")
		self.patron_table.pack(fill="both", expand=True)
		return self.patron_table

	## create scrollable frame for table
	def create_table_frame(self, master_container):
		self.table_scroll_frame = ctk.CTkScrollableFrame(
			master=master_container, width=600, height=350)
		self.table_scroll_frame.pack(pady=10, fill="both", expand=True)

	def update_patron_table(self, table_data):
		headers = table_data[0]
		rows = table_data[1:]
		self.display_table(headers, rows)

	def select_patron_row(self, row):

		# Deselect row
		if self.selected_row is not None:
			self.patron_table.deselect_row(self.selected_row)

		# Select row
		self.patron_table.select_row(row)

		self.selected_row = row
   
	def context_menu(self, event, row):
	   context_menu = tk.Menu(self, tearoff=0)
	   ## create right click dropdown menu items for table
	   context_menu.add_command(label="Edit", command=lambda: self.edit_patron_popup(self.patron_table.get(row,0)))
	   context_menu.add_command(label="Delete", command=lambda: self.controller.delete_user(row))
	   context_menu.tk_popup(event.x_root, event.y_root)
	   context_menu.grab_release()

	def open_edit_window(self, patron_data):
		## create popup
		edit_window = ctk.CTkToplevel(self)
		edit_window.title("Edit Patron")
		edit_window.geometry("450x550")
		edit_window.resizable(False, False)
		edit_window.transient(self)
		edit_window.grab_set()

		## header
		title = ctk.CTkLabel(edit_window, text="Edit Patron", font=("Times New Roman",28 , "bold"), text_color="#3f48cc")
		title.pack(pady=20)

		## form container
		form = ctk.CTkFrame(edit_window, fg_color="transparent")
		form.pack(fill="both", expand=True, padx=30, pady=10)

		## username
		ctk.CTkLabel(form, text="Username").pack(anchor="w")
		username_entry = ctk.CTkEntry(form, width=350)
		username_entry.pack(pady=(5, 15))

		## first name
		ctk.CTkLabel(form, text="First Name").pack(anchor="w")
		firstname_entry = ctk.CTkEntry(form, width=350)
		firstname_entry.pack(pady=(5, 15))

		## last name
		ctk.CTkLabel(form, text="Last Name").pack(anchor="w")
		lastname_entry = ctk.CTkEntry(form, width=350)
		astname_entry.pack(pady=(5, 15))

		## phone
		ctk.CTkLabel(form, text="Phone Number").pack(anchor="w")
		phone_entry = ctk.CTkEntry(form, width=350)
		phone_entry.pack(pady=(5, 15))

		## email
		ctk.CTkLabel(form, text="Email Address").pack(anchor="w")
		email_entry = ctk.CTkEntry(form, width=350)
		email_entry.pack(pady=(5, 15))

	
		username_entry.insert(0, patron_data["username"])
		firstname_entry.insert(0, patron_data["first_name"])
		lastname_entry.insert(0, patron_data["last_name"])
		phone_entry.insert(0, patron_data["patron_phone"])
		email_entry.insert(0, patron_data["email"])

		## buttons
		button_frame = ctk.CTkFrame(edit_window, fg_color="transparent")
		button_frame.pack(pady=20)

		cancel_button = self.custom_button("Cancel", button_frame, command=edit_window.destroy)
		cancel_button.pack(side="left", padx=10)

		save_button = self.custom_button("Save Changes",button_frame,command=lambda: self.controller.update_patron(
            patron_data["id"],username_entry.get(),firstname_entry.get(),lastname_entry.get(),
            phone_entry.get(),email_entry.get(),edit_window))
		save_button.pack(side="left", padx=10)   
    
####################################################################################
####################################################################################
############## generators/widgets ##################################################
####################################################################################
####################################################################################

	## text bar generator
	def text_bar(self, master_container=None, placeholder="Search", show=""):
		textBar = ctk.CTkEntry(
			master = master_container,
			placeholder_text = placeholder,
			height=20,
			width=260,
			corner_radius=2,
			font=("Times New Roman", 14),
			border_width = 3,
			border_color = "#000000"
		)
		return textBar
	
	## search bar
	def search_bar(self, widget_container, text="Search"):
		## create frame to store button and search bar together horizontally
		search_container = ctk.CTkFrame(master=widget_container, fg_color="transparent")
		search_container.pack(pady=10)
							
		## search text box
		patron_search = ctk.CTkEntry(master=search_container, placeholder_text=text, width=260)
		patron_search.pack(side="left", padx=5)
		patron_search.bind("<Return>", lambda event: self.controller.search_patrons(patron_search.get()))
			
		##search button
		search_button = self.custom_button(text="Search", master_container=search_container,
			command=lambda: self.controller.search_patrons(patron_search.get()))
		search_button.pack(side="left", padx=5)
		return patron_search
		
		
	## login bar for username and password
	def login_bar(self, text, master_container):
		loginBar = ctk.CTkEntry(
			placeholder_text=text,
			master=master_container,
			#textvariable=text_variable,
			height=30,
			width=200,
			corner_radius=2,
			font=("Times New Roman", 14, "bold"),
			border_width = 3,
			text_color = "#000000",
			border_color = "#000000"
		)	
		if text == "password":
			loginBar.configure(show="*")
		return loginBar
		
	##button generator	
	def custom_button(self, text, master_container=None, command=None):
		widthButtText = 180
		## if button is search button, then half size
		if text == "Search" or "Email" in text:
			widthButtText /= 2
		## create button
		button = ctk.CTkButton(
			master=master_container,
			width=widthButtText,
			height=30,
			text=text,
			command=command,
			corner_radius = 10,
			font = ("Times New Roman", 18, "bold"),
			fg_color = "#3f48cc",
			hover_color = "#2980b9",
			text_color = "#FFFFFF",
			border_width = 3,
			border_color = "#000000")
		return button	
		
	## page title generator
	def create_title(self, master_container, text="LCS"):
		title_label = ctk.CTkLabel( master=master_container, text=text, font=("Times New Roman", 45, "bold"), text_color="#000000")
		title_label.pack()
		return title_label
	
	## recovery text
	def recovery_message(self, master_container):
		recovery_text = ctk.CTkLabel(master=master_container, text="Enter email address associated with this account:", font=("Times New Roman", 20), text_color="#3f48cc")
		recovery_text.pack()
		return recovery_text
		
	## page header generator
	def create_header(self, text):
		header_label = ctk.CTkLabel(master=self, text=text, font=("Times New Roman", 20, "bold"), text_color="#000000")		
		header_label.place(relx=0, rely=0, anchor="nw", x=10, y=8)
		return header_label
	
	##dropdown menu generator
	def create_dropdown(self, options, container=None, text=None):
		## create custom border frame for dropdown menus
		border_frame = ctk.CTkFrame(
			master=container,
			fg_color="#000000"
			)
		border_frame.pack(pady=5)
		## create dropdown menu
		dropdown = ctk.CTkOptionMenu(
			master=border_frame,
			width=240,
			values=options,
			anchor="center",
			fg_color="#ffffff",
			text_color="#000000",
			button_color = "#ffffff",
			dropdown_fg_color="#ffffff",
			button_hover_color="#2980b9",
			dropdown_text_color="#000000"
			)
			
		dropdown.set(text)
		dropdown.pack(padx=3, pady=3)
		return dropdown

	##accordian generator
	def decompress_accordian(self, row_frame, table_frame, detail_frame, ROW_WIDTH):
		if row_frame.is_expanded:
			table_frame.grid_forget()
			row_frame.is_expanded = False
			row_frame.configure(height=40)
		else:
			detail_frame.grid(row=1, column=0, sticky="ew")
			row_frame.is_expanded = True
			row_frame.configure(height=row_frame.winfo_reqheight() + detail_frame.winfo_reqheight())
		accordian_header = ctk.CTkButton(
			row_frame,
			text="Fiction",
			anchor="w",
			font=("Times New Roman", 14, "bold"),
			height=40,
			width=ROW_WIDTH,
			fg_color="#3f48cc",
			hover_color="#2980b9"
				)
		accordian_header.grid(row=0, column=0, sticky="ew")
		row_frame.configure(height=40)
		return row_frame
	
	
####################################################################################
############## cleanup #############################################################
####################################################################################

	##call to clear buttons for new page
	def clear_window(self):
		for widget in self.winfo_children():
			widget.destroy()
		self.patron_table = None
		self.table_scroll_frame = None
		self.table_inner_frame = None
		
	## create dialog box which displays passed message parameter
	def error_popup(self, message):
		dialog_box = ctk.CTkToplevel(self)
		dialog_box.title("Error")
		dialog_box.resizable(False, False)

		## dialog box dimensions
		box_width = 300
		box_height = 140
		
		## center dialog box to window
		self.update_idletasks()
		x = self.winfo_x() + (self.winfo_width() //2) - (box_width //2)
		y = self.winfo_y() + (self.winfo_height() //2) - (box_height //2)
		dialog_box.geometry(f"{box_width}x{box_height}+{x}+{y}")
		dialog_box.attributes("-topmost", True)
		dialog_box.grab_set()
				
		ctk.CTkLabel(dialog_box, text=message).pack(pady=(25,15))
		ok_button = self.custom_button(text="accept", master_container=dialog_box, command=dialog_box.destroy)
		ok_button.pack()
=======
from PIL import Image
from CTkTable import CTkTable
import customtkinter as ctk
import user_services

class ManageUserInterface(ctk.CTk):
	def __init__(self):
		### initialize window on app start
		super().__init__()
		self.controller = None
		self.title("LCS")
		self.geometry("540x780")
		self.configure(fg_color="#FFFFFF")
	
	### pass the controller
	def set_controller(self, controller):
		self.controller = controller
		
	def switchUI(self, page):
		#clear old widgets before refreshing window
		self.clear_window()
		
		##create widget container that centers packed widgets 
		widget_container = ctk.CTkFrame(master=self, fg_color="transparent", width=540, height = 780)
		widget_container.place(relx=0.5, rely=0.5, anchor="center")
						
		### button grid for each page handled with match statement
		match page:
			
####################################################################################
############## login page ##########################################################
####################################################################################
			case "login":
				self.create_title(widget_container)
				open_book = ctk.CTkImage(
					Image.open("loginOpenBook.jpg"),
					size=(200,150)
					)
				open_book_label = ctk.CTkLabel(master=widget_container, image=open_book, text='')
				open_book_label.pack()
				
				## username text box
				text = "username"
				username_box = self.login_bar(text, widget_container)
				username_box.pack(pady=5)
				
				## password text box
				text = "password"
				password_box = self.login_bar(text, widget_container)
				password_box.pack(pady=5)
											
				##create login button
				##pack buttons to widget container
				self.login = self.custom_button(text = "login", master_container=widget_container, command=lambda: self.controller.login(username_box.get().strip(), password_box.get()))
				self.login.pack(pady=10)
						
				##pin exit button to bottom-right
				exit_button = self.custom_button(text="exit", master_container=self, command=self.controller.exit_app)
				exit_button.place(relx=1.0,rely=1.0,anchor="se",x=-10,y=-10)
					
				## account recovery button on login screen

				recovery_button = ctk.CTkButton(
					master=widget_container,
					width=180,
					height=30,
					text="Having trouble signing in?",
					font = ("Times New Roman", 14, "bold"),
					fg_color = "#ffffff",
					hover_color = "#2980b9",
					text_color = "#3f48cc",
					border_width = 3,
					border_color = "#ffffff",
					command=lambda: self.controller.navigate("recovery"))
				recovery_button.pack()
				
####################################################################################
############## patron main menu ####################################################
####################################################################################											
			case "patron_main":
				##create title widget
				self.create_title(widget_container)
				self.create_header("Welcome: " + str(self.controller.patron_manager.get_active_user()))
								
				##create image, then pack on top
				open_book = ctk.CTkImage(
					Image.open("loginOpenBook.jpg"),
					size=(200,150)
					)
				open_book_label = ctk.CTkLabel(master=widget_container, image=open_book, text='')
				open_book_label.pack()
								
				##create buttons
				##pack buttons to widget container
				self.button2 = self.custom_button(text = "Return Book", master_container=widget_container, command=lambda: self.controller.navigate("return_book"))
				self.button2.pack(pady=10)
				self.button1 = self.custom_button(text = "Book Catalog", master_container=widget_container, command=lambda: self.controller.navigate("book_catalog"))
				self.button1.pack(pady=10)
				self.button3 = self.custom_button(text="Pay Fines", master_container=widget_container, command=lambda: self.controller.navigate("pay_fines"))
				self.button3.pack(pady=10)
				
				##pin logout button to bottom-right
				logout_button = self.custom_button(text="Logout", master_container=self, command=self.controller.logout)
				logout_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## book catalog page ###################################################
####################################################################################					
			case "book_catalog":
				##create header
				self.create_header("Book Catalog")
														
				##pin return button to bottom-right
				logout_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				logout_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				

				## create book dropdown
				option_list = ["hold book","borrow book"]
				book_dropdown = self.create_dropdown(option_list, widget_container, text="-- select action --")
	
				## insert button for accepting dropdown selection
				self.dropdown_accept = self.custom_button(text = "accept", master_container=widget_container)
				self.dropdown_accept.pack(pady=10)
			
				
####################################################################################
############## librarian main page #################################################
####################################################################################	
			case "librarian_main":
					##create title widget
				self.create_title(widget_container)
				self.create_header("Welcome: " + str(self.controller.patron_manager.get_active_user()))
								
				##create image, then pack on top
				open_book = ctk.CTkImage(
					Image.open("loginOpenBook.jpg"),
					size=(200,150)
					)
				open_book_label = ctk.CTkLabel(master=widget_container, image=open_book, text='')
				open_book_label.pack()
								
				##create buttons
				##pack buttons to widget container
				self.managebooks_button = self.custom_button(text = "Manage Books", master_container=widget_container, command=lambda: self.controller.navigate("manage_books"))
				self.managebooks_button.pack(pady=10)
				self.managebooks_patrons = self.custom_button(text = "Manage Patrons", master_container=widget_container, command=lambda: self.controller.navigate("manage_patrons"))
				self.managebooks_patrons.pack(pady=10)
				self.createreports_button = self.custom_button(text="Create Reports", master_container=widget_container, command=lambda: self.controller.navigate("create_reports"))
				self.createreports_button.pack(pady=10)
				self.endDay_button = self.custom_button(text="End Day", master_container=widget_container, command=lambda: self.controller.navigate("end_day"))
				self.endDay_button.pack(pady=10)
								
				##pin logout button to bottom-right
				logout_button = self.custom_button(text="Logout", master_container=self, command=self.controller.logout)
				logout_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## book management page ################################################
####################################################################################									
			case "manage_books":
					##create title widget
				self.create_title(widget_container)
				self.create_header("Manage Books")
								
				# Ricardo System 3: in-page book management
				from ricardo_pages import render_book_management
				render_book_management(self, widget_container)

				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## patron management page ##############################################
####################################################################################	
			case "manage_patrons":
					##create title widget
				self.create_title(widget_container)
				self.create_header("Manage Patrons")
				
				self.search_bar(widget_container)

				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
								
####################################################################################
############## create reports ######################################################
####################################################################################									
			case "create_reports":
					##create title widget
				self.create_title(widget_container)
				self.create_header("Create Reports")
								
				
				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)	
									
####################################################################################
############## end day #############################################################
####################################################################################									
			case "end_day":
					##create title widget
				self.create_title(widget_container)
				self.create_header("End Day")
								

				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)		
						
####################################################################################
############## move book page ######################################################
####################################################################################	
			case "move_book":
				##create header
				self.create_title(widget_container)
				self.create_header("Move Books")
								
				## pack accordian table
				option_list = ["economics","fiction","history","mathematics", "non-fiction", "philosophy", "science", "hold shelf"]
				
				## create book dropdown

				book_dropdown = self.create_dropdown(option_list, widget_container, text="-- select shelf move destination --")
	
				## insert button for accepting dropdown selection
				self.dropdown_accept = self.custom_button(text = "move book", master_container=widget_container)
				self.dropdown_accept.pack(pady=10)
				
				
				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## book return #########################################################
####################################################################################					
			case "return_book":
				##create header
				self.create_title(widget_container)
				self.create_header("Return Book")
								
														
				##pin return button to bottom-right
				##pin logout button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
####################################################################################
############## patron & librarian user #############################################
####################################################################################	
			case "dual_usertype":
				##create title widget
				self.create_title(widget_container)
				self.create_header("Welcome: " + str(self.controller.patron_manager.get_active_user()))
								
				##create image, then pack on top
				open_book = ctk.CTkImage(
					Image.open("loginOpenBook.jpg"),
					size=(200,150)
					)
				open_book_label = ctk.CTkLabel(master=widget_container, image=open_book, text='')
				open_book_label.pack()
								
				##create buttons
				##pack buttons to widget container
				self.button2 = self.custom_button(text = "Return Book", master_container=widget_container, command=lambda: self.controller.navigate("return_book"))
				self.button2.pack(pady=10)
				self.button1 = self.custom_button(text = "Book Catalog", master_container=widget_container, command=lambda: self.controller.navigate("book_catalog"))
				self.button1.pack(pady=10)
				self.button3 = self.custom_button(text="Pay Fines", master_container=widget_container, command=lambda: self.controller.navigate("pay_fines"))
				self.button3.pack(pady=10)

				##create buttons
				##pack buttons to widget container
				self.managebooks_button = self.custom_button(text = "Manage Books", master_container=widget_container, command=lambda: self.controller.navigate("manage_books"))
				self.managebooks_button.pack(pady=10)
				self.managebooks_patrons = self.custom_button(text = "Manage Patrons", master_container=widget_container, command=lambda: self.controller.navigate("manage_patrons"))
				self.managebooks_patrons.pack(pady=10)
				self.createreports_button = self.custom_button(text="Create Reports", master_container=widget_container, command=lambda: self.controller.navigate("create_reports"))
				self.createreports_button.pack(pady=10)
				self.endDay_button = self.custom_button(text="End Day", master_container=widget_container, command=lambda: self.controller.navigate("end_day"))
				self.endDay_button.pack(pady=10)
								
				##pin logout button to bottom-right
				logout_button = self.custom_button(text="Logout", master_container=self, command=self.controller.logout)
				logout_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
					
####################################################################################
############## pay fines ###########################################################
####################################################################################					
			case "pay_fines":
				##create header
				self.create_title(widget_container)
				self.create_header("Pay Fines")
								
														
				##pin return button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)		
				
####################################################################################
############## recover email/password pages ########################################
####################################################################################	
			case "recovery":			
				##pin logout button to bottom-right
				self.create_header("Account Recovery")
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
				
				forgot_password = self.custom_button(text="Forgot Password", master_container=widget_container, command=lambda: self.controller.navigate("password_rec"))
				forgot_password.pack(pady=10)
				
				forgot_username = self.custom_button(text="Forgot Username", master_container=widget_container, command=lambda: self.controller.navigate("username_rec"))
				forgot_username.pack(pady=10)
				
			case "password_rec":
				self.create_header("Password Recovery")
				self.create_title(widget_container, "Enter email associated with this account:")

				text = "Enter email associated with this account"
				username_box = self.search_bar(widget_container, text)
				username_box.pack(pady=5)
				
				##pin return button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
								
			case "username_rec":
				self.create_header("Username Recovery")
				self.create_title(widget_container, "Username Recovery")

				text = "Enter email associated with this account"
				username_box = self.search_bar(widget_container, text)
				username_box.pack(pady=5)
				
				##pin return button to bottom-right
				return_button = self.custom_button(text="return", master_container=self,  command=self.controller.return_page)
				return_button.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)		
								
####################################################################################
####################################################################################
############## generators/widgets ##################################################
####################################################################################
####################################################################################	


	## text bar generator
	def text_bar(self, master_container=None, placeholder="Search", show=""):
		textBar = ctk.CTkEntry(
			master = master_container,
			placeholder_text = placeholder,
			height=20,
			width=260,
			corner_radius=2,
			font=("Times New Roman", 14),
			border_width = 3,
			border_color = "#000000"
		)
		return textBar
	
	## search bar
	def search_bar(self, widget_container, text="Search"):
		## create frame to store button and search bar together horizontally
		search_container = ctk.CTkFrame(master=widget_container, fg_color="transparent")
		search_container.pack(pady=10)
							
		## search text box
		search_box = self.login_bar(text, search_container)
		search_box.pack(side="left", pady=5, padx=10)
		search_box.bind("<Return>", lambda event: self.controller.search_patrons(search_box.get()))				

		##pack buttons to widget container
		self.search_butt = self.custom_button(text = "Search", master_container=search_container, command=lambda: self.controller.search_patrons(search_box.get()))
		self.search_butt.pack(pady=10)
		return search_container
				
	## login bar for username and password
	def login_bar(self, text, master_container):
		loginBar = ctk.CTkEntry(
			placeholder_text=text,
			master=master_container,
			#textvariable=text_variable,
			height=30,
			width=200,
			corner_radius=2,
			font=("Times New Roman", 14, "bold"),
			border_width = 3,
			text_color = "#000000",
			border_color = "#000000"
		)
		
		if text == "password":
			loginBar.configure(show="*")
		return loginBar
		
	##button generator	
	def custom_button(self, text, master_container=None, command=None):
		widthButtText = 180
		## if button is search button, then half size
		if text == "Search":
			widthButtText /= 2
		## create button
		button = ctk.CTkButton(
			master=master_container,
			width=widthButtText,
			height=30,
			text=text,
			command=command,
			corner_radius = 10,
			font = ("Times New Roman", 18, "bold"),
			fg_color = "#3f48cc",
			hover_color = "#2980b9",
			text_color = "#FFFFFF",
			border_width = 3,
			border_color = "#000000")
		return button	
		
	## page title generator
	def create_title(self, master_container, text="LCS"):
		title_label = ctk.CTkLabel( master=master_container, text=text, font=("Times New Roman", 45, "bold"), text_color="#000000")
		title_label.pack()
		return title_label
		
	## page header generator
	def create_header(self, text):
		header_label = ctk.CTkLabel(master=self, text=text, font=("Times New Roman", 20, "bold"), text_color="#000000")		
		header_label.place(relx=0, rely=0, anchor="nw", x=10, y=8)
		return header_label
	
	##dropdown menu generator
	def create_dropdown(self, options, container=None, text=None):
		## create custom border frame for dropdown menus
		border_frame = ctk.CTkFrame(
			master=container,
			fg_color="#000000"
			)
		border_frame.pack(pady=5)
		## create dropdown menu
		dropdown = ctk.CTkOptionMenu(
			master=border_frame,
			width=240,
			values=options,
			anchor="center",
			fg_color="#ffffff",
			text_color="#000000",
			button_color = "#ffffff",
			dropdown_fg_color="#ffffff",
			button_hover_color="#2980b9",
			dropdown_text_color="#000000"
			)
			
		dropdown.set(text)
		dropdown.pack(padx=3, pady=3)
		return dropdown

	##accordian generator
	def decompress_accordian():
		if row_frame.is_expanded:
			table_frame.grid_forget()
			row_frame.is_expanded = False
			row_frame.configure(height=40)
		else:
			detail_frame.grid(row=1, column=0, sticky="ew")
			row_frame.is_expanded = True
			row_frame.configure(height=row_frame.winfo_reqheight() + detail_table.winfo_reqheight())
		accordian_header = ctk.CTKButton(
			row_frame,
			text="Fiction",
			anchor="w",
			font=("Times New Roman", 14, "bold"),
			height=40,
			width=ROW_WIDTH,
			fg_color="#3f48cc",
			hover_color="#2980b9"
				)
		accordian_header.grid(row=0, column=0, sticky="ew")
		row_frame.configure(height=40)
		return row_frame
	
	
####################################################################################
############## cleanup #############################################################
####################################################################################

	##call to clear buttons for new page
	def clear_window(self):
		for widget in self.winfo_children():
			widget.destroy()
		
	## create dialog box which displays passed message parameter
	def error_popup(self, message):
		dialog_box = ctk.CTkToplevel(self)
		dialog_box.title("Error")
		dialog_box.resizable(False, False)

		## dialog box dimensions
		box_width = 300
		box_height = 140
		
		## center dialog box to window
		self.update_idletasks()
		x = self.winfo_x() + (self.winfo_width() //2) - (box_width //2)
		y = self.winfo_y() + (self.winfo_height() //2) - (box_height //2)
		dialog_box.geometry(f"{box_width}x{box_height}+{x}+{y}")
		dialog_box.attributes("-topmost", True)
		dialog_box.grab_set()
				
		ctk.CTkLabel(dialog_box, text=message).pack(pady=(25,15))
		ok_button = self.custom_button(text="accept", master_container=dialog_box, command=dialog_box.destroy)
		ok_button.pack()
	
if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
>>>>>>> fcdce1ac9ec5b02c6f38c5300e6215403c926db3
