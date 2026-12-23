"""Phone at 3% — gate: 1-140 chars, one sentence, phone's voice.

Candidates weighed (instant premise > surprise turn > phone voice):
1. "Tell my charger I loved her, and tell the flashlight app this
   is all its fault." Sweet, a familiar farewell shape.
2. "3% left, so quickly: your screen time report was right about
   both of us." Sharp, slightly abstract.
3. WINNER: "With my last 3%, I choose to say this instead of saving
   your 7 a.m. alarm; tomorrow, we both learn something." The phone
   spends its dying breath on spite, the cost is concrete and
   tomorrow-shaped, and the shared lesson lands as the last beat.
   Revision pass: "your alarm" given its exact hour, 7 a.m.
"""
import os

LINE = (
    "With my last 3%, I choose to say this instead of saving your "
    "7 a.m. alarm; tomorrow, we both learn something."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    assert len(LINE.encode("utf-8")) == len(LINE)  # pure ASCII
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
