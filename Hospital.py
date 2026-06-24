class Patient:

    def __init__(self,patient_id ,name,age,disease):
        self.patient_id = patient_id
        self.name = name    
        self.age = age
        self.disease = disease
    
    def display(self):
        print(f"patient_id : {self.patient_id}")
        print(f"name : {self.name}")
        print(f"age : {self.age}")
        print(f"diseseas : {self.disease}")
        print("----------------------------")






            
        