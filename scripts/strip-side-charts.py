"""Remove the language pie chart and the radar chart from github-profile-3d-contrib SVGs.

Both charts use only public-repository data, so they misrepresent work done in
private repositories. Each chart is a top-level <g> with a transform attribute;
the 3D calendar and the footer text are top-level <g> elements without one.
"""
import pathlib
import sys
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def strip(path: pathlib.Path) -> int:
    tree = ET.parse(path)
    root = tree.getroot()
    charts = [c for c in root if c.tag == f"{{{SVG_NS}}}g" and c.get("transform")]
    for chart in charts:
        root.remove(chart)
    if charts:
        tree.write(path, encoding="unicode", xml_declaration=False)
    return len(charts)


if __name__ == "__main__":
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "profile-3d-contrib")
    for svg in sorted(folder.glob("*.svg")):
        print(f"{svg.name}: removed {strip(svg)} chart(s)")
