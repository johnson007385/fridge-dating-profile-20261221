import os

ENTRY = "Single: he opens me at 2 a.m., stares at six hot sauces and one egg, then closes me hungry \u2014 I'm his fridge, and that's his dating strategy too: lots of heat, no meal."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
