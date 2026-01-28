import uuid
from datetime import datetime
from src import utils

def generate_payload():
    correlation_id = str(uuid.uuid4())
    incident_id = str(uuid.uuid4())
    contact_number = utils.generate_bangladeshi_phone()
    dob = utils.generate_dob_16_to_25()
    survivor_name = utils.generate_random_name()
    reporting_date = utils.generate_exact_past_date(7)

    return {
        "CorrelationId": correlation_id,
        "IncidentId": incident_id,
        "IncidentInfo": {
            "IncidentType": "Dower",
            "Date": utils.generate_date_may_sept_2025(),
            "RelationOfAccused": "Father", # From curl: "Father", keeping dynamic or static? Curl had "Father". Dhaka has "Unknown". Keeping specific to curl for now.
            "IsEmergencySupport": False,
            "EmergencySupportType": None,
            "EmergencyRemarks": None,
            "ReportingDate": reporting_date
        },
        "SurvivorInfo": {
            "Name": survivor_name,
            "DateOfBirth": dob,
            "Religion": "Muslim",
            "Age": 0, 
            "ContactNumber": contact_number,
            "Gender": "Man",
            "HasDisability": False,
            "MaritalStatus": "Single"
        },
        "InformerInfo": {
            "Type": "Myself",
            "SubType": None,
            "Name": "N/A",
            "Gender": "Others",
            "ContactNumber": "N/A"
        },
        "LocationInfo": {
            "Division": {
                "LocationId": "a8bed4d0-badc-4084-b40b-9301a4edada3",
                "Name": "Chittagong",
                "Level": 1,
                "LevelTitle": "Division",
                "ParentLocationId": None
            },
            "District": {
                "LocationId": "5e01bd2a-4cdd-4ef7-8218-73bffc4049fc",
                "Name": "Cox's Bazar",
                "Level": 2,
                "LevelTitle": "District",
                "ParentLocationId": "a8bed4d0-badc-4084-b40b-9301a4edada3"
            },
            "Upazilla": {
                "LocationId": "b15a372d-782d-4cb9-b141-9a6a48bfcbaf",
                "Name": "Chakaria",
                "Level": 3,
                "LevelTitle": "Upazila",
                "ParentLocationId": "5e01bd2a-4cdd-4ef7-8218-73bffc4049fc"
            },
            "Union": {
                "LocationId": "39db572e-5c73-4039-8c8e-16a0bb90652b",
                "Name": "Badarkhali",
                "Level": 4,
                "LevelTitle": "Union",
                "ParentLocationId": "b15a372d-782d-4cb9-b141-9a6a48bfcbaf"
            },
            "WardAddress": None,
            "VillageAddress": None,
            "PostOffice": None
        }
    }
