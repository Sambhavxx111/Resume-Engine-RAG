from pathlib import Path
from typing import Any

import pdfplumber

from app.utils.text_cleaner import clean_text


def extract_pdf_text(path: str | Path) -> str:
    pages: list[str] = []
    with pdfplumber.open(str(path)) as pdf:
        for page in pdf.pages:
            pages.append(page.extract_text(x_tolerance=1, y_tolerance=3) or "")
    return clean_text("\n\n".join(pages))


def extract_pdf_layout(path: str | Path) -> dict[str, Any]:
    page_infos: list[dict[str, Any]] = []
    with pdfplumber.open(str(path)) as pdf:
        for page in pdf.pages:
            words = page.extract_words() or []
            tables = page.find_tables() or []
            images = getattr(page, "images", []) or []
            x_positions = [round(float(w["x0"]) // 40 * 40) for w in words if "x0" in w]
            page_infos.append(
                {
                    "width": page.width,
                    "height": page.height,
                    "word_count": len(words),
                    "table_count": len(tables),
                    "image_count": len(images),
                    "x_buckets": x_positions,
                }
            )
    return {"pages": page_infos, "page_count": len(page_infos)}

