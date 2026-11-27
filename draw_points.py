from PIL import Image

WIDTH, HEIGHT = 960, 540
INPUT_FILE = "DS5.txt"
OUTPUT_FILE = "result.png"

def load_points(path):
    points = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 2:
                points.append((int(parts[0]), int(parts[1])))
    return points

def main():
    points = load_points(INPUT_FILE)
    img = Image.new("RGB", (WIDTH, HEIGHT), "white")
    px = img.load()
    for x, y in points:
        # (0,0) у нижньому лівому куті: Y інвертуємо, бо в зображенні 0 зверху
        iy = HEIGHT - 1 - y
        if 0 <= x < WIDTH and 0 <= iy < HEIGHT:
            px[x, iy] = (0, 0, 0)
    img.save(OUTPUT_FILE)
    print(f"Точок: {len(points)}, збережено у {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
