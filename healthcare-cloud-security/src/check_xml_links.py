
from pathlib import Path
import xml.etree.ElementTree as ET

XML_FOLDER = Path(__file__).resolve().parents[1] / "data" / "xml"


def local_name(tag):
    return tag.split("}", 1)[-1] if "}" in tag else tag


def get_child(element, name):
    for child in element:
        if local_name(child.tag) == name:
            return child
    return None


def get_value(element, name):
    child = get_child(element, name)

    if child is None:
        return "Not found"

    # FHIR XML commonly stores primitive values
    # in a value attribute.
    return child.attrib.get("value", child.text or "Not found")


def get_reference(element, name):
    parent = get_child(element, name)

    if parent is None:
        return "Not found"

    reference = get_child(parent, "reference")

    if reference is None:
        return "Not found"

    return reference.attrib.get(
        "value",
        reference.text or "Not found"
    )


def inspect_file(filename):
    path = XML_FOLDER / filename

    if not path.exists():
        print(f"\n{filename}: File not found")
        return

    root = ET.parse(path).getroot()
    resource_type = local_name(root.tag)

    print(f"\nResource: {resource_type}")
    print("Resource ID:", get_value(root, "id"))

    if resource_type == "Patient":
        print("Patient resource identified.")

    elif resource_type in ("Observation", "Encounter", "Condition"):
        print("Patient reference:", get_reference(root, "subject"))

        if resource_type == "Observation":
            print("Encounter reference:", get_reference(root, "encounter"))


if __name__ == "__main__":
    for filename in [
        "patients.xml",
        "observations.xml",
        "encounters.xml",
        "conditions.xml",
    ]:
        inspect_file(filename)
