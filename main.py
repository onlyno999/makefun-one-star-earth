import os

ENTRY = "One star. Advertised 'blue planet', mostly water, no refund policy, and the locals keep arguing about the weather they caused. Would not orbit again."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip() + "\n")

if __name__ == "__main__":
    main()
