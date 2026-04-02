import pdfplumber


class PDFReader:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self._text = None

    def extract_text(self) -> str:
        if self._text:
            return self._text

        full_text = []
        with pdfplumber.open(self.pdf_path) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text:
                    full_text.append(f"[Page {i+1}]\n{text}")

        self._text = "\n\n".join(full_text)
        return self._text

    def get_summary_chunk(self, max_chars=8000) -> str:
        text = self.extract_text()
        return text[:max_chars] + ("..." if len(text) > max_chars else "")