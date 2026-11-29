
"""
XML-backed access-control test data.

Uses the Patient/example FHIR resource.
This is a test identity, not real authentication.
"""

XML_TEST_USERS = {
    "xml_patient": {
    "role": "patient",
    "patient_id": "example",
    "clearance_level": 3,
},
    "xml_doctor": {
        "role": "doctor",
        "department": "General Medicine",
        "assigned_patient_ids": ["example"],
        "clearance_level": 4,
        "patient_id": None,
    },
    "xml_nurse": {
        "role": "nurse",
        "department": "General Medicine",
        "assigned_patient_ids": ["example"],
        "clearance_level": 3,
        "patient_id": None,
    },
}

XML_TEST_RECORDS = {
    "xml_observation": {
        "patient_id": "example",
        "department": "General Medicine",
        "sensitivity_level": 3,
        "resource_type": "Observation",
    },
    "xml_encounter": {
        "patient_id": "example",
        "department": "General Medicine",
        "sensitivity_level": 3,
        "resource_type": "Encounter",
    },
    "xml_condition": {
        "patient_id": "example",
        "department": "General Medicine",
        "sensitivity_level": 3,
        "resource_type": "Condition",
    },
}

XML_TEST_RELATIONSHIPS = {
    "example": {
        "doctor_ids": ["xml_doctor"],
        "nurse_ids": ["xml_nurse"],
    }
}
