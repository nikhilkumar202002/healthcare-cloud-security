
from pathlib import Path
import xml.etree.ElementTree as ET
from collections import Counter

XML_FOLDER = Path(__file__).resolve().parents[1] / "data" / "xml"


def clean_tag(tag):
    """Remove XML namespace from a tag name."""
    return tag.split("}", 1)[-1] if "}" in tag else tag


def inspect_xml_files():
    files = sorted(XML_FOLDER.glob("*.xml"))

    if not files:
        print("No XML files found in data/xml/")
        return

    print(f"Found {len(files)} XML file(s)\n")

    for file_path in files:
        print("=" * 55)
        print("File:", file_path.name)

        try:
            tree = ET.parse(file_path)
            root = tree.getroot()

            print("XML is valid: YES")
            print("Root element:", clean_tag(root.tag))

            child_tags = Counter(
                clean_tag(child.tag) for child in root
            )

            print("\nDirect child elements:")
            for tag, count in child_tags.most_common():
                print(f"  {tag}: {count}")

            all_tags = Counter(
                clean_tag(element.tag)
                for element in root.iter()
            )

            print("\nMost common XML elements:")
            for tag, count in all_tags.most_common(15):
                print(f"  {tag}: {count}")

        except ET.ParseError as error:
            print("XML is invalid or incomplete:", error)

        except OSError as error:
            print("File could not be read:", error)


if __name__ == "__main__":
    inspect_xml_files()
