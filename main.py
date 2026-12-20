import os

ENTRY = "rent's due so i brought u a dead bird. u screamed?? fine, from now on i pay in socks like a normal tenant"


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
