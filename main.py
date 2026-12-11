import os

ENTRY = '★★★☆☆ He tells the GPS "good girl" for one left turn, but six years of me not eating the couch gets "what did you do?" He shares his fries, so I\'m renewing the lease.'

def main():
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
