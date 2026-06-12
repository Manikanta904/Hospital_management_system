from abc import ABC,abstractmethod
class Person(ABC):
    def __init__(self,id,name,age,phone):
        self.id=id
        self.name=name
        self.age=age
        self.phone=phone
    @abstractmethod
    def display_details(self):
       pass


class Doctor(Person):

    def __init__(self,doc_id,name,age,phone,specialization,con_fee):
        super().__init__(doc_id,name,age,phone)
        self.doc_id=doc_id
        self.specialization=specialization
        self.__con_fee=con_fee

    def get_consultation_fee(self):
        return self.__con_fee
    
    def set_consultation_fee(self,fee):
        if fee>0:
            self.__con_fee=fee
        else:
            print("Invalid fee")

    def display_details(self):
        return f"DcotorID :{self.doc_id} name:{self.name} specialization:{self.specialization} consualtion fee:{self.__con_fee}"



class Patient(Person):
    def __init__(self,patient_id,name,age,phone,disease,adm_sts):
        super().__init__(patient_id,name,age,phone)
        self.patient_id=patient_id
        self.disease=disease
        self.adm_sts=adm_sts
        self.__medical_history=[]

    def add_medical_history(self,record):
        self.__medical_history.append(record)

    def get_medical_history(self):
        return self.__medical_history
    
    def display_details(self):
        return f"PatientID: {self.patient_id} Name:{self.name} Disease:{self.disease} admin_status:{self.adm_sts}"
    
class Appointments():
    def __init__(self,a_id,doc_id,patient_id,date,time):
        self.a_id=a_id
        self.doc_id=doc_id
        self.patient_id=patient_id
        self.date=date
        self.time=time
    

doctors={}

# Custom Exceptions

class DoctorNotFoundException(Exception):
    pass

class PatientNotFoundException(Exception):
    pass

class AppointmentAlreadyExistsException(Exception):
    pass

class InvalidAgeException(Exception):
    pass

class InvalidFeeException(Exception):
    pass

class BillingException(Exception):
    pass


#Feature -1 : ADD DOCTORS
def add_doctors():

    try:

        doc_id=input("Enter Doctor ID: ")
        name=input("Enter Name: ")
        age=int(input("Enter Age: "))
        phone=input("Enter Phone: ")
        specialization=input("Enter Specialization: ")
        fee=int(input("Enter Consultation Fee: "))

        if doc_id in doctors:
            print("Doctor ID already exists")
            return

        if age<=0:
            raise InvalidAgeException("Age must be greater than zero")

        if fee<=0:
            raise InvalidFeeException("Consultation fee must be greater than zero")

        doctor=Doctor(
            doc_id,
            name,
            age,
            phone,
            specialization,
            fee
        )

        doctors[doc_id]=doctor

        print("Doctor added successfully")

    except (InvalidAgeException,InvalidFeeException) as e:
        print(e)

#FEATURE-2 : ADD PATIENTS
patients={}
diseases=set()
def add_patient():
    patient_id = input("Enter Patient ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    phone = input("Enter Phone Number: ")
    disease=input("Enter the disease name: ")
    if patient_id in patients:
        print("Invalid id ")
    
    if age<=0:
        raise InvalidAgeException("Age must be greater than zero")

    patient=Patient(
        patient_id,
        name,
        age,
        phone,
        disease,"Admitted"
    )
    patients[patient_id]=patient
    diseases.add(disease)
    print("Patient added succesfully")


#Feature 3 : View all doctors

def view_doctors():
      for doctor in doctors.values():
        print(doctor.display_details())

#Feature 4: view all patients

def view_patients():
    for patient in patients.values():
        print(patient.display_details())

#feature 5: Search doctor

def search_doctor(doc_id):

    try:
        if doc_id not in doctors:
            raise DoctorNotFoundException("Doctor does not exist")

        print(doctors[doc_id].display_details())

    except DoctorNotFoundException as e:
        print(e)

#feature 6 :Search patient 

def search_patient(patient_id):

    try:

        if patient_id not in patients:
            raise PatientNotFoundException("Patient does not exist")

        print(patients[patient_id].display_details())

    except PatientNotFoundException as e:
        print(e)

#Feature 7: book appointment 

appointments=[]
def book_appointment():

    try:

        appointment_id = input("Enter Appointment ID: ")
        doc_id = input("Enter Doctor ID: ")
        patient_id = input("Enter Patient ID: ")
        date = input("Enter Date: ")
        time = input("Enter Time: ")

        if doc_id not in doctors:
            raise DoctorNotFoundException("Doctor does not exist")

        if patient_id not in patients:
            raise PatientNotFoundException("Patient does not exist")

        for appointment in appointments:

            if appointment.date == date and appointment.time == time:
                raise AppointmentAlreadyExistsException(
                    "Appointment slot already booked"
                )

        appointment = Appointments(
            appointment_id,
            doc_id,
            patient_id,
            date,
            time
        )

        appointments.append(appointment)

        print("Appointment booked successfully")

    except (
        DoctorNotFoundException,
        PatientNotFoundException,
        AppointmentAlreadyExistsException
    ) as e:
        print(e)

#feature 8 : view appointments

def view_appointments():
    for appointment in appointments:
        doctor=doctors[appointment.doc_id]
        patient=patients[appointment.patient_id]
        print("AppointmetID : ", appointment.a_id)
        print("Doctor Name:",doctor.name)
        print("Patient Name:",patient.name)
        print("Date:",appointment.date)
        print("Time",appointment.time)

#feature 9: add treatment record

def add_treat_record():

    try:

        patient_id = input("Enter Patient ID: ")

        if patient_id not in patients:
            raise PatientNotFoundException("Patient does not exist")

        treatment = input("Enter Treatment Description: ")

        patient = patients[patient_id]

        patient.add_medical_history(treatment)

        print("Treatment record added successfully")

    except PatientNotFoundException as e:
        print(e)

#feature 10: view treatement history

def view_treatment_history():

    try:

        patient_id = input("Enter Patient ID: ")

        if patient_id not in patients:
            raise PatientNotFoundException("Patient does not exist")

        patient = patients[patient_id]

        print(patient.get_medical_history())

    except PatientNotFoundException as e:
        print(e)


#feature 11 : generate bill

def generate_bill():

    try:

        patient_id = input("Enter Patient ID: ")

        medicine_charges = int(input("Enter Medicine Charges: "))

        lab_charges = int(input("Enter Lab Charges: "))

        doctor_id = None

        for appointment in appointments:

            if appointment.patient_id == patient_id:
                doctor_id = appointment.doc_id
                break

        if doctor_id is None:
            raise BillingException("Billing calculation failed")

        doctor = doctors[doctor_id]

        consultation_fee = doctor.get_consultation_fee()

        total_bill = (
            consultation_fee
            + medicine_charges
            + lab_charges
        )

        print("Billing Summary")
        print("Consultation Fee :", consultation_fee)
        print("Medicine Charges :", medicine_charges)
        print("Lab Charges :", lab_charges)
        print("Total Bill :", total_bill)

    except BillingException as e:
        print(e)

#feature 12:  discharge patient

def discharge_patient():

    try:

        patient_id = input("Enter Patient ID: ")

        if patient_id not in patients:
            raise PatientNotFoundException(
                "Patient does not exist"
            )

        patient = patients[patient_id]

        patient.adm_sts = "Discharged"

        print("Patient discharged successfully")

    except PatientNotFoundException as e:
        print(e)

#feature 13 : Generate reports 

def generate_reports():

    print("------REPORT------")
    print("Total Doctors :", len(doctors))
    print("Total Patients :", len(patients))
    print("Total Appointments :", len(appointments))
    print("Unique Diseases :", diseases)
    revenue = 0
    for doctor in doctors.values():
        revenue += doctor.get_consultation_fee()
    print("Total Revenue Generated :", revenue)


while True:

    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")

    print("1. Add Doctor")
    print("2. Add Patient")
    print("3. View Doctors")
    print("4. View Patients")
    print("5. Search Doctor")
    print("6. Search Patient")
    print("7. Book Appointment")
    print("8. View Appointments")
    print("9. Add Treatment Record")
    print("10. View Treatment History")
    print("11. Generate Bill")
    print("12. Discharge Patient")
    print("13. Generate Reports")
    print("14. Exit")

    choice=int(input("Enter your choice: "))

    if choice==1:
        add_doctors()

    elif choice==2:
        add_patient()

    elif choice==3:
        view_doctors()

    elif choice==4:
        view_patients()

    elif choice==5:
        doc_id=input("Enter Doctor ID: ")
        search_doctor(doc_id)

    elif choice==6:
        patient_id=input("Enter Patient ID: ")
        search_patient(patient_id)

    elif choice==7:
        book_appointment()

    elif choice==8:
        view_appointments()

    elif choice==9:
        add_treat_record()

    elif choice==10:
        view_treatment_history()

    elif choice==11:
        generate_bill()

    elif choice==12:
        discharge_patient()

    elif choice==13:
        generate_reports()

    elif choice==14:
        print("Thank You")
        break


    else:
        print("Invalid Choice")