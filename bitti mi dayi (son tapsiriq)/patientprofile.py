from databasa import Database

class Profile:
    def __init__(self,current_user):
        self.db=Database()
        self.current_user=current_user

    def user_profile(self):
        while True:
            print("")
            print("=====Xeste Paneli=====")
            print("1-Profile bax")
            print("2-Melumatlari deyis")
            print("3-Sifreni deyis")
            print("4-Hesabi sil")
            print("5-Cixis")

            choice=input("Secim:")
            if choice=="1":
                self.show_profile()
            elif choice=="2":
                self.edit_profile()
            elif choice=="3":
                self.change_password()
            elif choice=="4":
                deleted=self.delete_account()
                if deleted:
                    break
            elif choice=="5":
                break
            else:
                print("Secim yanlisdir")

    def show_profile(self):
        user=self.current_user
        if user["treated"]:
            status="Mualice olundu"
        else:
            status="Mualice olunmayib"
        print("")
        print("=====Profil=====")
        print("Ad:",user["username"])
        print("Soyad:",user["surname"])
        print("Telefon:",user["phone"])
        print("Yas:",user["age"])
        print("Xestelik:",user["disease"])
        print("Status:",status)

    def edit_profile(self):
        username=input("Yeni ad:")
        surname=input("Yeni soyad:")
        phone=input("Yeni telefon:")
        age=input("Yeni yas:")
        disease=input("Yeni xestelik:")

        if username=="":
            print("Ad bos ola bilmez")
            return
        if not phone.isdigit():
            print("Telefon yalniz reqem olmalidir")
            return
        if not age.isdigit():
            print("Yas yalniz reqem olmalidir")
            return

        patients=self.db.load_patients()
        old_name=self.current_user["username"]

        if username!=old_name:
            for other in patients:
                if other["username"]==username:
                    print("Bu ad artiq var")
                    return

        for patient in patients:
            if patient["username"]==old_name:
                patient["username"]=username
                patient["surname"]=surname
                patient["phone"]=phone
                patient["age"]=age
                patient["disease"]=disease
                self.current_user=patient
                self.db.save_patients(patients)
                print("Melumatlar yenilendi")
                return

    def change_password(self):
        new_password=input("Yeni sifre:")
        if new_password=="":
            print("Sifre bos ola bilmez")
            return

        patients=self.db.load_patients()
        name=self.current_user["username"]
        for patient in patients:
            if patient["username"]==name:
                patient["password"]=new_password
                self.current_user=patient
                self.db.save_patients(patients)
                print("Sifre deyisdirildi")
                return

    def delete_account(self):
        answer=input("Hesab silinsin b/x:")
        if answer.lower()=="b":
            patients=self.db.load_patients()
            name=self.current_user["username"]
            new_list=[]
            for patient in patients:
                if patient["username"]!=name:
                    new_list.append(patient)
            self.db.save_patients(new_list)
            print("Hesab silindi")
            return True
        print("Silinme legv edildi")
        return False