from Hospital import Patient


class HospitalManagement:

   def __init__(self):
      print("Welcome to Hospital Management System")
      self.patients=[]

   def  add_patient(self):
      patient_id = (int(input("Enter Patient id->")))
      name = input("Enter Patient name->")
      age = (int(input("Enter Patient age->")))
      disease  = input("Enter Disease->")

      p1 = Patient(patient_id,name,age,disease)
      self.patients.append(p1)
      print("Patient added successfully")



   def displat_patient(self):
      if not self.patients:
         print("No patients found")
      for patient in self.patients:
         patient.display()

   def Search_patient(self):
       patient_id = (int(input("Enter the patient id")))

   def update_patient(self):
       patient_id = (int(input("Enter the patient id")))

   def delete_patient_record(self): 
      patient_id =(int(input("Enter the patient id"))) 