<<<<<<< HEAD
from controller import AppController
from userInterface import ManageUserInterface
import sys
	
def main(args):
	UI = ManageUserInterface()
	app = AppController(UI)
	app.run()
	
	return 
	
if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

=======
from controller import AppController
from userInterface import ManageUserInterface
import sys
	
def main(args):
	UI = ManageUserInterface()
	app = AppController(UI)
	app.run()
	
	return 
	
if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
>>>>>>> fcdce1ac9ec5b02c6f38c5300e6215403c926db3
