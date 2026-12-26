"""One-line review of a year, filed by its unwilling star."""

PARTS = {
    "genre": "A slow-burning dramedy",
    "plot": "where the hero answers emails, reheats rice, and calls it character development",
    "verdict": "three stars, would not rewatch 2026",
}


MAX_CHARS = 180


def assemble(parts):
    assert list(parts) == ["genre", "plot", "verdict"], list(parts)
    assert all(value.strip() and not value.endswith(".")
               for value in parts.values())
    line = f"{parts['genre']} {parts['plot']} — {parts['verdict']}."
    assert len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and "  " not in line
    assert "2026" in line and "stars" in line
    return line


if __name__ == "__main__":
    print(assemble(PARTS))
