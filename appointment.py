from datetime import datetime

class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, appointment_date):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_date = self.validate_date(appointment_date)

    def validate_date(self, date_str):
        try:
            return datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format")

    def to_string(self):
        date_str = self.appointment_date.strftime("%Y-%m-%d")
        return f"{self.appointment_id},{self.patient_id},{self.doctor_id},{date_str}"

    @staticmethod
    def from_string(data):
        appointment_id, patient_id, doctor_id, date = data.strip().split(",")
        return Appointment(appointment_id, patient_id, doctor_id, date)
