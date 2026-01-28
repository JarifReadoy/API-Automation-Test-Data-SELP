import uuid
import random
from src import utils

def generate_payload():
    correlation_id = str(uuid.uuid4())
    girl_profile_id = str(uuid.uuid4())
    
    name = utils.generate_bangladeshi_girl_name()
    birth_date = utils.generate_dob_14_to_17()
    contact_number = utils.generate_bangladeshi_phone()
    
    # Static or random data for other fields based on the example
    # Using the exact structure from the curl command provided
    
    # Dynamic Parent Info
    father_name = utils.generate_bangladeshi_male_name()
    father_contact = utils.generate_bangladeshi_phone()
    mother_name = utils.generate_bangladeshi_girl_name()
    mother_contact = utils.generate_bangladeshi_phone()
    
    father_income = random.randint(5000, 50000)
    mother_income = random.randint(0, 30000)
    guardian_income = 0 # Defaulting to 0 for simplicity or can be random
    total_family_income = father_income + mother_income + guardian_income
    
    household_members = random.randint(2, 10)

    return {
        "CorrelationId": correlation_id,
        "GirlProfileId": girl_profile_id,
        "Name": name,
        "BirthDate": birth_date,
        "ContactNumber": contact_number,
        "NidOrBirthRegistration": utils.generate_16_digit_id(),
        "StudentShip": 1,
        "Class": 4,
        "InstitutionType": 1,
        "HasDisability": True,
        "DisabilityType": 10,
        "DisabilityCardNumber": "12312312323",
        "Location": {
            "Division": {
                "LocationId": "36e7ce23-3d78-49f2-9c28-4c5e1772c14b",
                "Name": "Dhaka",
                "Level": 1,
                "LevelTitle": "Division",
                "ParentLocationId": None
            },
            "District": {
                "LocationId": "ec5e7afd-adc3-4502-bb1b-5ef9a3917910",
                "Name": "Gazipur",
                "Level": 2,
                "LevelTitle": "District",
                "ParentLocationId": "36e7ce23-3d78-49f2-9c28-4c5e1772c14b"
            },
            "Upazilla": {
                "LocationId": "d22c808e-929e-4d16-a6e7-046a03b4c3de",
                "Name": "Gazipur Sadar",
                "Level": 3,
                "LevelTitle": "Upazila",
                "ParentLocationId": "ec5e7afd-adc3-4502-bb1b-5ef9a3917910"
            },
            "Union": {
                "LocationId": "ae8417e4-fdd9-4cdf-b08d-4461b99ad21a",
                "Name": "Baria",
                "Level": 4,
                "LevelTitle": "Union",
                "ParentLocationId": "d22c808e-929e-4d16-a6e7-046a03b4c3de"
            },
            "WardAddress": "123123",
            "VillageAddress": "Test",
            "PostOffice": "Test"
        },
        "LandMark": "Test",
        "GuardianInfo": {
            "FatherName": father_name,
            "FatherContactNumber": father_contact,
            "FatherOccupation": 8,
            "MotherName": mother_name,
            "MotherContactNumber": mother_contact,
            "MotherOccupation": 39,
            "GuardianName": father_name, # Assuming father is guardian
            "GuardianContactNumber": father_contact,
            "GuardianOccupation": 8,
            "NoOfHouseHoldMembers": household_members,
            "FatherIncome": father_income,
            "MotherIncome": mother_income,
            "GuardianIncome": guardian_income,
            "totalFamilyIncome": total_family_income
        },
        "IsFinancialSupportRecipient": True,
        "FinancialSupportClass": 1
    }
