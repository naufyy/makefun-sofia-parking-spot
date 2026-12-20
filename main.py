import os

ENTRY = (
    "Out until Jan 5. Anything urgent, ask Sofia — she has my password, "
    "my calendar, and, since Tuesday, my parking spot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
