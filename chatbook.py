class Project:
    def __init__(self):
        self.user_name = ''
        self.password = ''
        self.loggedin = False

    def menu(self):
        choice = input(
            "\nEnter Your Choice:\n"
            "1 -> Signup\n"
            "2 -> Signin\n"
            "3 -> Post\n"
            "4 -> Exit\n"
        )

        if choice == "1":
            self.signup()

        elif choice == "2":
            self.signin()

        elif choice == "3":
            self.post()

        elif choice == "4":
            print("Exiting...")
            exit()

        else:
            print("Invalid choice!")

        self.menu()   # loop again

    def signup(self):
        email = input("Enter Your Email/Username: ")
        password = input("Enter Your Password: ")

        self.user_name = email
        self.password = password

        print("Signup successful!\n")

    def signin(self):
        if self.user_name == '' and self.password == '':
            print("Please signup first!\n")
        else:
            uname = input("Enter your username: ")
            pwd = input("Enter your password: ")

            if self.user_name == uname and self.password == pwd:
                print("Login successful!\n")
                self.loggedin = True
            else:
                print("Wrong credentials!\n")

    def post(self):
        if self.loggedin:
            msg = input("Enter your post: ")
            print("Posted:", msg, "\n")
        else:
            print("Please login first!\n")


# Run program
obj = Project()
obj.menu()