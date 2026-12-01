import os

REVIEW = "One star. Advertised as a paradise, but the air is on fire, the neighbours keep drilling, and the landlord has ignored my tickets for 4.5 billion years."
assert 1 <= len(REVIEW) <= 180, "entry must be 1-180 chars"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW.strip())
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
