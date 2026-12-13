import os

ENTRY = 'Five stars for sunsets, minus three because your knees announce weather, your brain replays awkward hellos from 2014, and lunch requires dishes. ★★☆☆☆'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
