"""One-line review of a year, filed by its unwilling star."""

PARTS = {
    "genre": "A slow-burning dramedy",
    "plot": "where the hero answers emails, reheats rice, and calls it character development",
    "verdict": "three stars, would not rewatch 2026",
}


def assemble(parts):
    line = f"{parts['genre']} {parts['plot']} - {parts['verdict']}."
    assert len(line) <= 180, len(line)
    assert "2026" in line and "stars" in line
    return line


print(assemble(PARTS))
