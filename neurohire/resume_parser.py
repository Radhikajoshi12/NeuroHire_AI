
from io import BytesIO
import pypdf

from neurohire.errors import ResumeError


def extract_resume_text(file_bytes: bytes, max_chars: int = 45000) -> str:
    if not file_bytes:
        raise ResumeError("The uploaded resume is empty.")

    try:
        reader = pypdf.PdfReader(BytesIO(file_bytes), strict=False)

        if reader.is_encrypted:
            raise ResumeError(
                "This PDF is password-protected. Upload an unlocked PDF."
            )

        if not reader.pages:
            raise ResumeError("The uploaded PDF contains no pages.")

        chunks = []

        for page in reader.pages:
            try:
                chunks.append(page.extract_text() or "")
            except Exception:
                chunks.append("")

        text = "\n".join(chunks).strip()

    except ResumeError:
        raise
    except Exception as exc:
        raise ResumeError(f"Unable to read this PDF: {exc}") from exc

    if len(text) < 40:
        raise ResumeError(
            "No readable text found. Scanned PDFs requiring OCR "
            "are not supported in this version."
        )

    return text[:max_chars]
