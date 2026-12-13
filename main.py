import os

# The nostril joke is specific, everyday, and instantly visual.
# "Stuck in beta" keeps the product-review voice in the punchline.
# Three stars fits: the senses work, just never both nostrils at once.
ENTRY = "Being human: great senses, but one nostril is permanently stuck in beta. ★★★☆☆"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
