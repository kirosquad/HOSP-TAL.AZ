from auth import Auth
from patientprofile import Profile
from admin import Admin

class App:
    def __init__(self):
        self.auth=Auth()
        self.admin=Admin()
        self.current_user=None

    def start(self):
        while True:
            print("")
            print("=====HOSPITAL AZ=====")
            print("1-Daxil ol")
            print("2-Qeydiyyat")
            print("3-Cixis")

            choice=input("Secim:")
            if choice=="1":
                self.login()
            elif choice=="2":
                self.auth.register()
            elif choice=="3":
                print("Program baglandi")
                break
            else:
                print("Secim yanlisdir")

    def login(self):
        result=self.auth.login()
        if result=="admin":
            self.admin.admin_panel()
        elif result is not None:
            self.current_user=result
            profile=Profile(self.current_user)
            profile.user_profile()
            self.current_user=None

app=App()
app.start()