
from pathlib import Path
import xml.etree.ElementTree as ET

XML_FOLDER = Path(__file__).resolve().parents[1] / "data" / "xml"


def local_name(tag):
    return tag.split("}", 1)[-1] if "}" in tag else tag


def find_child(element, name):
    for child in element:
        if local_name(child.tag) == name:
            return child
    return None


def get_text(element, name):
    child = find_child(element, name)
    return child.text.strip() if child is not None and child.text else "Not found"


def get_reference(element, parent_name):
    parent = find_child(element, parent_name)

    if parent is None:
        return "Not found"

    return get_text(parent, "reference")


def inspect_file(filename):
    path = XML_FOLDER / filename

    if not path.exists():
        print(f"{filename}: File not found")
        return

    root = ET.parse(path).getroot()
    resource_type = local_name(root.tag)

    print(f"\nResource: {resource_type}")
    print("Resource ID:", get_text(root, "id"))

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
