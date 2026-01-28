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
            "RelationOfAccused": "Unknown",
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
            "WardAddress": None,
            "VillageAddress": None,
            "PostOffice": None
        }
    }
