from io import BytesIO
import pytest
from reportlab.pdfgen import canvas
from neurohire.resume_parser import extract_resume_text
from neurohire.errors import NeuroHireError


def make_pdf(text: str) -> bytes:
    stream = BytesIO()
    pdf = canvas.Canvas(stream)
    pdf.drawString(40, 780, text)
    pdf.save()
    return stream.getvalue()


def test_extracts_text_from_pdf():
    content = make_pdf("Candidate has Python and data analysis project experience.")
    assert "Python" in extract_resume_text(content)


def test_rejects_empty_pdf_bytes():
    with pytest.raises(NeuroHireError):
        extract_resume_text(b"")
