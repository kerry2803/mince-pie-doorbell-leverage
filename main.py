import os

ENTRY = "I ate the last pie at 6:04; the doorbell camera also saw Dad eat the other five, so shall we call it even before Mum wakes?"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY
    assert 1 <= len(ENTRY) <= 160
    assert "pie" in ENTRY and "6:04" in ENTRY


if __name__ == "__main__":
    main()
