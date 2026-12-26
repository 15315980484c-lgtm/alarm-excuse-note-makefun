import os

LINE = (
    "I rang at 7:00, 7:09, and 7:18; she hit snooze, hid me under a pillow, "
    "and still blamed me—please excuse her lateness, I'm the clock she outsmarted."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except Exception:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
