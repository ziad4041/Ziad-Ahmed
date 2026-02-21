from patient import Patient
from doctor import Doctor
from appointment import Appointment

class HospitalSystem:
    def __init__(self):
        self.patients = {}
        self.doctors = {}
        self.appointments = {}

    # ---------------- LOAD & SAVE ----------------
    def load_data(self):
        try:
            with open("patients.txt", "r") as f:
                for line in f:
                    p = Patient.from_string(line)
                    self.patients[p.patient_id] = p
        except FileNotFoundError:
            pass

        try:
            with open("doctors.txt", "r") as f:
                for line in f:
                    d = Doctor.from_string(line)
                    self.doctors[d.doctor_id] = d
        except FileNotFoundError:
            pass

        try:
            with open("appointments.txt", "r") as f:
                for line in f:
                    a = Appointment.from_string(line)
                    self.appointments[a.appointment_id] = a
        except FileNotFoundError:
            pass

    def save_data(self):
        with open("patients.txt", "w") as f:
            for p in self.patients.values():
                f.write(p.to_string() + "\n")

        with open("doctors.txt", "w") as f:
            for d in self.doctors.values():
                f.write(d.to_string() + "\n")

        with open("appointments.txt", "w") as f:
            for a in self.appointments.values():
                f.write(a.to_string() + "\n")

    # ---------------- ADD METHODS ----------------
    def add_patient(self, patient):
        if patient.patient_id in self.patients:
            raise ValueError("Duplicate patient ID")
        self.patients[patient.patient_id] = patient

    def add_doctor(self, doctor):
        if doctor.doctor_id in self.doctors:
            raise ValueError("Duplicate doctor ID")
        self.doctors[doctor.doctor_id] = doctor

    def add_appointment(self, appointment):
        if appointment.patient_id not in self.patients:
            raise ValueError("Patient does not exist")
        if appointment.doctor_id not in self.doctors:
            raise ValueError("Doctor does not exist")
        if not self.doctors[appointment.doctor_id].availability:
            raise ValueError("Doctor not available")

        self.doctors[appointment.doctor_id].set_availability(False)
        self.appointments[appointment.appointment_id] = appointment

    # ---------------- MENU ----------------
    def menu(self):
        print("\n1. Add Patient")
        print("2. Add Doctor")
        print("3. Create Appointment")
        print("4. Exit")
