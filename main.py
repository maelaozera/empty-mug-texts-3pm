import os

LINE = (
    "3:07 pm. it's me, your mug, empty since lunch. "
    "i've posed behind you on three video calls already — "
    "please refill me, i'm not just set dressing."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
