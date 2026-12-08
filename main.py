import os

LINE = "My manager called a meeting about why we have too many meetings, then booked a follow-up to review the action items from the meeting about the meetings."

def main():
    assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry must be 1-280 non-blank chars"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
