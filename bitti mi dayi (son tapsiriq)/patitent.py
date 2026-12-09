class Patient:
    def __init__(self,username,surname,password,phone,age,disease,treated=False):
        self.username=username
        self.surname=surname
        self.password=password
        self.phone=phone
        self.age=age
        self.disease=disease
        self.treated=treated

    def to_dict(self):
        return self.__dict__
    