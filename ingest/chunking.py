def split_into_chunks(text: str, max_lines: int = 5, step: int = 4) -> list[str]:
    """Split text into section chunks, windowing long sections with 1 line of overlap."""
    blocks = [b.strip() for b in text.split("\n\n") if b.strip()]
    chunks = []
    for block in blocks:
        lines = block.splitlines()
        if len(lines) <= max_lines:
            chunks.append(block)
            continue
        for start in range(0, len(lines), step):
            chunks.append("\n".join(lines[start:start + max_lines]))
            if start + max_lines >= len(lines):
                break
    return chunks