import os

ENTRY = (
    "I renamed every variable data2 so "
    "the production password hides in plain sight, "
    "and so do the username, the database, "
    "the backup, and the admin key."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
