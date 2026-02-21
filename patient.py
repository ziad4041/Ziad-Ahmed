class Patient:
    def __init__(self, patient_id, name, age, gender, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = self.validate_age(age)
        self.gender = gender
        self.disease = disease
        self.visit_history = []

    def validate_age(self, age):
        if age <= 0:
            raise ValueError("Age must be a positive number")
        return age

    def update_details(self, name=None, age=None, gender=None, disease=None):
        if name:
            self.name = name
        if age:
            self.age = self.validate_age(age)
        if gender:
            self.gender = gender
        if disease:
            self.disease = disease

    def to_string(self):
        return f"{self.patient_id},{self.name},{self.age},{self.gender},{self.disease}"

    @staticmethod
    def from_string(data):
        patient_id, name, age, gender, disease = data.strip().split(",")
        return Patient(patient_id, name, int(age), gender, disease)
