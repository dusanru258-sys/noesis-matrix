"""Bound and validate uploaded Office archives before parsing."""
import zipfile
from typing import BinaryIO
from xml.etree import ElementTree
MAX_ARCHIVE_BYTES = 64 * 1024**2

class MaterialError(ValueError):
    """A safe, user-facing source-file error."""

_OFFICE = {
    ".docx": ("word/document.xml", "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"),
    ".pptx": ("ppt/presentation.xml", "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"),
}


def validate_office_archive(file: BinaryIO, suffix: str):
    """Bound XML/media expansion and validate the OPC main-part type before loading."""
    try:
        part, content_type = _OFFICE[suffix]
        with zipfile.ZipFile(file) as archive:
            files = archive.infolist()
            if len(files) > 2500 or sum(entry.file_size for entry in files) > MAX_ARCHIVE_BYTES:
                raise MaterialError("文档解压后超出单次处理上限，请拆分章节再上传。")
            if any(entry.flag_bits & 1 or entry.filename.lower().endswith("vbaproject.bin") for entry in files):
                raise MaterialError("请使用无密码、无宏的课件副本。")
            names = set(archive.namelist())
            if len(names) != len(files) or part not in names:
                raise ValueError("Missing or duplicate office parts")
            if archive.getinfo("[Content_Types].xml").file_size > 2 * 1024**2:
                raise ValueError("OPC manifest limit")
            manifest = ElementTree.fromstring(archive.read("[Content_Types].xml"))
            if not any(entry.get("PartName") == "/" + part and entry.get("ContentType") == content_type
                       for entry in manifest):
                raise ValueError("Mismatched office type")
    except MaterialError:
        raise
    except (ValueError, OSError, zipfile.BadZipFile, KeyError, ElementTree.ParseError, RuntimeError):
        raise MaterialError("请上传与扩展名相符、可正常打开的 Word 或 PowerPoint 文件。") from None
    finally:
        file.seek(0)

