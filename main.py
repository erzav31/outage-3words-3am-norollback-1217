import os

LINE = "Prod Is Down (I deployed my 3 a.m. confidence, and it had no rollback)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
