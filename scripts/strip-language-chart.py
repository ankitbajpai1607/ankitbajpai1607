"""Remove the language pie chart from github-profile-3d-contrib SVGs.

The pie chart is the top-level <g> placed at x=40. Its data covers only
public repositories, so it misrepresents work done in private repositories.
"""
import pathlib
import sys
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def strip(path: pathlib.Path) -> bool:
    tree = ET.parse(path)
    root = tree.getroot()
    removed = False
    for child in list(root):
        if child.tag == f"{{{SVG_NS}}}g" and child.get("transform", "").replace(" ", "").startswith("translate(40,"):
            root.remove(child)
            removed = True
    if removed:
        tree.write(path, encoding="unicode", xml_declaration=False)
    return removed


if __name__ == "__main__":
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "profile-3d-contrib")
    for svg in sorted(folder.glob("*.svg")):
        print(f"{svg.name}: {'stripped' if strip(svg) else 'no chart found'}")
