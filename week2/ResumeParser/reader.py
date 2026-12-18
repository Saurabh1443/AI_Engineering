from abc import ABC, abstractmethod
from pathlib import Path
from pypdf import PdfReader as _PdfReader
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph


class Reader(ABC):
    @abstractmethod
    def read(self, filepath: str) -> str:
        """Return the text content of the file."""


class ReaderFactory:
    _readers: dict[str, type[Reader]] = {}

    @classmethod
    def register(cls, extension: str):
        def decorator(reader_cls: type[Reader]):
            cls._readers[extension.lower()] = reader_cls
            return reader_cls
        return decorator

    @classmethod
    def get_reader(cls, filepath: str) -> Reader:
        ext = Path(filepath).suffix.lower()
        reader_cls = cls._readers.get(ext)
        if reader_cls is None:
            raise ValueError(f"No reader available for '{ext}' files")
        return reader_cls()


@ReaderFactory.register(".pdf")
class PdfReader(Reader):
    def read(self, filepath: str) -> str:
        reader = _PdfReader(filepath)
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n\n".join(pages).strip()


@ReaderFactory.register(".docx")
class DocReader(Reader):
    def read(self, filepath: str) -> str:
        doc = Document(filepath)
        lines = []

        for child in doc.element.body.iterchildren():
            if child.tag.endswith("}p"):                      # paragraph
                text = Paragraph(child, doc).text.strip()
                if text:
                    lines.append(text)
            elif child.tag.endswith("}tbl"):                  # table (common in resumes)
                for row in Table(child, doc).rows:
                    cells = [c.text.strip() for c in row.cells if c.text.strip()]
                    if cells:
                        lines.append(" | ".join(cells))

        return "\n".join(lines)