from patitent import Patient
from databasa import Database

class Auth:
    def __init__(self):
        self.db=Database()

    def login(self):
        username=input("Ad:")
        password=input("Sifre:")

        if username=="admin" and password=="admin":
            return "admin"

        patients=self.db.load_patients()
        for patient in patients:
            if patient["username"]==username:
                if patient["password"]==password:
                    return patient
        print("Ad ve ya sifre yanlisdir")
        return None

    def register(self):
        username=input("Ad:")
        surname=input("Soyad:")
        password=input("Sifre:")
        phone=input("Telefon:")
        age=input("Yas:")
        disease=input("Xestelik:")

        if username=="" or password=="":
            print("Ad ve sifre bos ola bilmez")
            return
        if not phone.isdigit():
            print("Telefon yalniz reqem olmalidir")
            return
        if not age.isdigit():
            print("Yas yalniz reqem olmalidir")
            return

        patients=self.db.load_patients()
        for patient in patients:
            if patient["username"]==username:
                print("Bu ad artiq movcuddur")
                return

        new_patient=Patient(
            username,
            surname,
            password,
            phone,
            age,
            disease
        )
        patients.append(new_patient.to_dict())
        self.db.save_patients(patients)
        print("Qeydiyyat tamamlandi")