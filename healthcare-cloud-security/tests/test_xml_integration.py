
from src.xml_data_loader import load_healthcare_data


def test_patient_xml_loaded():
    data = load_healthcare_data()

    assert data["patient"]["id"] == "example"


def test_observation_xml_loaded():
    data = load_healthcare_data()

    assert data["observation"]["id"] == "example"


def test_encounter_xml_loaded():
    data = load_healthcare_data()

    assert data["encounter"]["id"] == "example"


def test_condition_xml_loaded():
    data = load_healthcare_data()

    assert data["condition"]["id"] == "example"


def test_observation_patient_reference():
    data = load_healthcare_data()

    assert data["observation"]["patient_reference"] == "Patient/example"


def test_encounter_patient_reference():
    data = load_healthcare_data()

    assert data["encounter"]["patient_reference"] == "Patient/example"


def test_condition_patient_reference():
    data = load_healthcare_data()

    assert data["condition"]["patient_reference"] == "Patient/example"


def test_observation_encounter_reference():
    data = load_healthcare_data()

    assert data["observation"]["encounter_reference"] == "Encounter/example"
