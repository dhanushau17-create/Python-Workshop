class Application:
        def __init__(self, application_name, catogary, company, app_size, no_of_users, ratings):
             self.application_name=application_name
             self.catogary = catogary
             self.company = company
             self.app_size = app_size
             self.no_of_users = no_of_users
             self.ratings = ratings

        def signup(self):
            print(f"sigup done,{self.application_name}")

        def login(self):
            print(f"wellcome to application,{self.application_name}")

        def logout(self):
            print("thank you for using")
        def info(self):
                print(f"welcome to application:{self.application_name}\n catogary:{self.catogary} \n company:{self.company} \n app_size:{self.app_size}")

app1 = Application("instagram","social media", "meta", 4.4, 1000, 3.4)
app2 = Application("instagram","social media", "meta", 4.4, 1000, 3.4)
app1.signup()
app1.login()
app1.logout()
app1.info()
