from hospital_system import HospitalSystem
from patient import Patient
from doctor import Doctor
from appointment import Appointment

system = HospitalSystem()
system.load_data()

while True:
    try:
        system.menu()
        choice = int(input("Choose option: "))

        if choice == 1:
            p = Patient(
                input("ID: "),
                input("Name: "),
                int(input("Age: ")),
                input("Gender: "),
                input("Disease: ")
            )
            system.add_patient(p)
            print("Patient added successfully")

        elif choice == 2:
            d = Doctor(
                input("ID: "),
                input("Name: "),
                int(input("Age: ")),
                input("Gender: "),
                input("Specialty: ")
            )
            system.add_doctor(d)
            print("Doctor added successfully")

        elif choice == 3:
            a = Appointment(
                input("Appointment ID: "),
                input("Patient ID: "),
                input("Doctor ID: "),
                input("Date (YYYY-MM-DD): ")
            )
            system.add_appointment(a)
            print("Appointment created successfully")

        elif choice == 4:
            system.save_data()
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice")

    except Exception as e:
        print("Error:", e)
