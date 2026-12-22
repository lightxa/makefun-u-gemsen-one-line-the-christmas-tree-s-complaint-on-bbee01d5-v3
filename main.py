import os

LINE = "Three weeks holding a crooked star, hot lights and 47 ornaments over a bowl nobody refilled, and at 6 a.m. you want merry — I'm mostly flammable."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)

if __name__ == "__main__":
    main()
