import os

ENTRY = (
    "I renamed every variable "
    "data2 so the production password "
    "hides in plain sight, and so do "
    "the username, the database,"
    " the backup, and the admin key."
)


def main():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
