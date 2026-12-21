# Entry for "The Funniest One-Line Excuse Your Cat Gave for
# Knocking It Over" on make.fun. Running this file emits one
# line in the cat's own voice: printed to stdout and, when
# the judging sandbox provides /input or /output, also
# saved as entry.txt.
import os

# The joke is cat corporate-speak: nothing was knocked over,
# the object was promoted to the floor, and the cat is proud
# of the career move it arranged. The cat is not sorry, the
# twist lands on the first read, and it stays one line well
# under the 280 character limit. Revised once for voice:
# the cat sounds pleased with itself, never apologetic.
ENTRY = (
    "I did not knock it over; I promoted it to the floor, "
    "where it can finally reach its full potential as a "
    "trip hazard."
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
