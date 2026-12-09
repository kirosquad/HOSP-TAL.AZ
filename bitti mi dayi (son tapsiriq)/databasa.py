import json
import os

class Database:
    FILE_NAME="patients.json"

    def load_patients(self):
        if not os.path.exists(self.FILE_NAME):
            self.save_patients([])
        with open(self.FILE_NAME,"r")as f:
            return json.load(f)

    def save_patients(self,patients):
        with open(self.FILE_NAME,"w")as f:
            json.dump(patients,f,indent=4)