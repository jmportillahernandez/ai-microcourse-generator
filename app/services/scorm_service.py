import zipfile
from pathlib import Path
from app.services.html_service import build_course_html
from app.utils.file_utils import ensure_generated_dir


def build_imsmanifest(course_id: int, course_title: str) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="course_{course_id}" version="1.0"
    xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2"
    xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="
    http://www.imsproject.org/xsd/imscp_rootv1p1p2 imscp_rootv1p1p2.xsd
    http://www.adlnet.org/xsd/adlcp_rootv1p2 adlcp_rootv1p2.xsd">
    <organizations default="ORG1">
        <organization identifier="ORG1">
            <title>{course_title}</title>
            <item identifier="ITEM1" identifierref="RES1">
                <title>{course_title}</title>
            </item>
        </organization>
    </organizations>
    <resources>
        <resource identifier="RES1" type="webcontent" adlcp:scormtype="sco" href="index.html">
            <file href="index.html"/>
        </resource>
    </resources>
</manifest>
"""


def export_scorm_package(course_id: int, course_content: dict) -> str:
    base_dir = ensure_generated_dir()
    course_dir = base_dir / f"course_{course_id}"
    course_dir.mkdir(parents=True, exist_ok=True)

    html_path = course_dir / "index.html"
    manifest_path = course_dir / "imsmanifest.xml"
    zip_path = base_dir / f"course_{course_id}_scorm.zip"

    html_content = build_course_html(course_content)
    manifest_content = build_imsmanifest(course_id, course_content["title"])

    html_path.write_text(html_content, encoding="utf-8")
    manifest_path.write_text(manifest_content, encoding="utf-8")

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        zipf.write(html_path, arcname="index.html")
        zipf.write(manifest_path, arcname="imsmanifest.xml")

    return str(zip_path)