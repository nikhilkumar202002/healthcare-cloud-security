
from pathlib import Path
import xml.etree.ElementTree as ET

XML_FOLDER = Path(__file__).resolve().parents[1] / "data" / "xml"


def local_name(tag):
    """Remove the XML namespace from a tag."""
    return tag.split("}", 1)[-1]


def find_child(element, name):
    """Find a direct child by tag name."""
    for child in element:
        if local_name(child.tag) == name:
            return child
    return None


def get_value(element, name):
    """Read a FHIR primitive value."""
    child = find_child(element, name)

    if child is None:
        return None

    return child.attrib.get("value", child.text)


def get_reference(element, name):
    """Read a FHIR resource reference."""
    parent = find_child(element, name)

    if parent is None:
        return None

    reference = find_child(parent, "reference")

    if reference is None:
        return None

    return reference.attrib.get("value", reference.text)


def load_resource(filename):
    path = XML_FOLDER / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing XML file: {filename}")

    root = ET.parse(path).getroot()

    return root


def load_healthcare_data():
    patient = load_resource("patients.xml")
    observation = load_resource("observations.xml")
    encounter = load_resource("encounters.xml")
    condition = load_resource("conditions.xml")

    data = {
        "patient": {
            "id": get_value(patient, "id")
        },
        "observation": {
            "id": get_value(observation, "id"),
            "patient_reference": get_reference(observation, "subject"),
            "encounter_reference": get_reference(observation, "encounter")
        },
        "encounter": {
            "id": get_value(encounter, "id"),
            "patient_reference": get_reference(encounter, "subject")
        },
        "condition": {
            "id": get_value(condition, "id"),
            "patient_reference": get_reference(condition, "subject")
        }
    }

    return data


if __name__ == "__main__":
    healthcare_data = load_healthcare_data()

    print("FHIR XML DATA LOADED SUCCESSFULLY")
    print("--------------------------------")

    for resource_name, resource in healthcare_data.items():
        print(f"\n{resource_name.upper()}")
        for field, value in resource.items():
            print(f"{field}: {value}")

    patient_id = healthcare_data["patient"]["id"]
    expected_reference = f"Patient/{patient_id}"

    print("\nREFERENCE VALIDATION")
    for resource_name in ["observation", "encounter", "condition"]:
        reference = healthcare_data[resource_name]["patient_reference"]
        status = "PASSED" if reference == expected_reference else "FAILED"
        print(f"{resource_name}: {status}")
