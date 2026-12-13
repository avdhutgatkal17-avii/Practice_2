
import threading
import time

# Creating Patient class
class Patient:
    def __init__(self, patient_id, name, age, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease

    def display_details(self):
        print("\nPatient ID:", self.patient_id)
        print("Patient Name:", self.name)
        print("Age:", self.age)
        print("Disease:", self.disease)


# Creating Hospital class
class Hospital:

    def __init__(self):
        self.patients = []
        self.lock = threading.Lock()

    # Registering patient
    def register_patient(self, patient):
        with self.lock:
            print("\nRegistering patient...")
            time.sleep(2)

            self.patients.append(patient)

            print("Patient registered successfully!")
            patient.display_details()

    # Assigning doctor
    def assign_doctor(self, patient):
        print("\nAssigning doctor to", patient.name)
        time.sleep(2)

        if patient.disease == "Heart":
            doctor = "Dr. Sharma (Cardiologist)"
        elif patient.disease == "Skin":
            doctor = "Dr. Patil (Dermatologist)"
        elif patient.disease == "Fever":
            doctor = "Dr. Joshi (General Physician)"
        else:
            doctor = "Dr. Mehta (Specialist)"

        print("Doctor Assigned:", doctor)

    # Patient consultation
    def consultation(self, patient):
        print("\nConsultation started for", patient.name)
        time.sleep(3)

        print("Patient", patient.name, "is being consulted.")
        print("Consultation completed successfully!")

    # Generate bill
    def generate_bill(self, patient):
        print("\nGenerating bill for", patient.name)
        time.sleep(2)

        consultation_fee = 500
        medicine_fee = 800
        room_charge = 1000

        total = consultation_fee + medicine_fee + room_charge

        print("Consultation Fee:", consultation_fee)
        print("Medicine Fee:", medicine_fee)
        print("Room Charges:", room_charge)
        print("Total Bill:", total)


# Main program
hospital = Hospital()

patient1 = Patient(101, "Rahul", 25, "Heart")

# Creating different threads
t1 = threading.Thread(
    target=hospital.register_patient,
    args=(patient1,)
)

t2 = threading.Thread(
    target=hospital.assign_doctor,
    args=(patient1,)
)

t3 = threading.Thread(
    target=hospital.consultation,
    args=(patient1,)
)

t4 = threading.Thread(
    target=hospital.generate_bill,
    args=(patient1,)
)

# Starting threads
print("HOSPITAL MANAGEMENT SYSTEM")

t1.start()
t2.start()
t3.start()
t4.start()

# Waiting for all threads
t1.join()
t2.join()
t3.join()
t4.join()

print("\nAll hospital operations completed!")
