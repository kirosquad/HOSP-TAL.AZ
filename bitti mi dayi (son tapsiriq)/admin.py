from databasa import Database

class Admin:
    def __init__(self):
        self.db=Database()

    def admin_panel(self):
        while True:
            print("")
            print("=====Admin Paneli=====")
            print("1-Butun xesteleri goster")
            print("2-Xesteni sil")
            print("3-Xesteni yenile")
            print("4-Xesteni mualice olundu et")
            print("5-Cixis")

            choice=input("Secim:")
            if choice=="1":
                self.show_patients()
            elif choice=="2":
                self.delete_patient()
            elif choice=="3":
                self.edit_patient()
            elif choice=="4":
                self.mark_treated()
            elif choice=="5":
                break
            else:
                print("Secim yanlisdir")

    def show_patients(self):
        patients=self.db.load_patients()
        if len(patients)==0:
            print("Xeste yoxdur")
            return
        for i,patient in enumerate(patients):
            if patient["treated"]:
                status="Mualice olundu"
            else:
                status="Mualice olunmayib"
            print("")
            print("Nomre:",i+1)
            print("Ad:",patient["username"])
            print("Soyad:",patient["surname"])
            print("Telefon:",patient["phone"])
            print("Yas:",patient["age"])
            print("Xestelik:",patient["disease"])
            print("Status:",status)

    def get_selected_patient(self):
        patients=self.db.load_patients()
        if len(patients)==0:
            print("Xeste yoxdur")
            return None
        self.show_patients()
        try:
            index=int(input("Xeste nomresi:"))-1
        except ValueError:
            print("Reqem daxil edin")
            return None
        if index<0 or index>=len(patients):
            print("Yanlis nomre")
            return None
        return patients,index

    def delete_patient(self):
        result=self.get_selected_patient()
        if result is None:
            return
        patients,index=result
        patients.pop(index)
        self.db.save_patients(patients)
        print("Xeste silindi")

    def edit_patient(self):
        result=self.get_selected_patient()
        if result is None:
            return
        patients,index=result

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

        for i,other in enumerate(patients):
            if i!=index and other["username"]==username:
                print("Bu ad artiq var")
                return

        patient=patients[index]
        patient["username"]=username
        patient["surname"]=surname
        patient["phone"]=phone
        patient["age"]=age
        patient["disease"]=disease
        self.db.save_patients(patients)
        print("Xeste melumatlari yenilendi")

    def mark_treated(self):
        result=self.get_selected_patient()
        if result is None:
            return
        patients,index=result
        if patients[index]["treated"]:
            print("Bu xeste artiq mualice olunub")
            return
        patients[index]["treated"]=True
        self.db.save_patients(patients)
        print("Xeste mualice olundu")