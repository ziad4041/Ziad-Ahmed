class Doctor:
    def __init__(self, doctor_id, name, age, gender, specialty):
        self.doctor_id = doctor_id
        self.name = name
        self.age = age
        self.gender = gender
        self.specialty = specialty
        self.availability = True

    def set_availability(self, status):
        self.availability = status

    def to_string(self):
        return f"{self.doctor_id},{self.name},{self.age},{self.gender},{self.specialty},{self.availability}"

    @staticmethod
    def from_string(data):
        doctor_id, name, age, gender, specialty, availability = data.strip().split(",")
        doctor = Doctor(doctor_id, name, int(age), gender, specialty)
        doctor.availability = availability == "True"
        return doctor
