from pathlib import Path

from app.parser.pdf_parser import extract_pdf_layout


def check_formatting(path: str | Path | None = None, text: str = "") -> list[dict[str, str]]:
    warnings: list[dict[str, str]] = []
    if path:
        layout = extract_pdf_layout(path)
        for idx, page in enumerate(layout["pages"], start=1):
            if page["table_count"] > 0:
                warnings.append({"type": "tables", "severity": "medium", "message": f"Page {idx} contains tables that may parse poorly in ATS systems."})
            if page["image_count"] > 2:
                warnings.append({"type": "graphics", "severity": "medium", "message": f"Page {idx} contains multiple graphics/images."})
            buckets = page["x_buckets"]
            dense_buckets = len({b for b in buckets if buckets.count(b) >= 8})
            if dense_buckets >= 3:
                warnings.append({"type": "multi_column", "severity": "high", "message": f"Page {idx} appears to use a multi-column layout."})

    lowered = text.lower()
    if "tableau" not in lowered and text.count("|") > 8:
        warnings.append({"type": "pipes_or_tables", "severity": "medium", "message": "Text contains many pipe characters, often caused by table layouts."})
    if len([line for line in text.splitlines() if len(line.strip()) <= 2]) > 20:
        warnings.append({"type": "fragmented_text", "severity": "low", "message": "Resume text appears fragmented; verify PDF text extraction order."})
    return warnings

