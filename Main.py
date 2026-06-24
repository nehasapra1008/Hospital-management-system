from HospitalManagementSystem import HospitalManagement
obj = HospitalManagement()
while True:
    print("\n=====Hospital Management System")
    print("1. Add patient")
    print("2. Display all patient")
    print("3.Search patient")
    print("4.Update disease")
    print("5.Delete patient record")

    Choice =(input("Enter the choice->"))
    
    if Choice == "1":
        print("Add patient")
        obj.add_patient()

    elif Choice == "2":
        obj.displat_patient()

    elif Choice == "3":
        obj.search_patient()

    elif Choice == "4":
        obj.update_patient()

    elif Choice == "5":
        print("Delete patient record")

    else:
        print("invalid choice try again")
        break       










        
             

