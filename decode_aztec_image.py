import sys
import pathlib
import cv2
import zxingcpp

def decode_image(path: str):
    p = pathlib.Path(path)
    if not p.exists():
        print(f"File not found: {p}", file=sys.stderr)
        return 2

    img = cv2.imread(str(p), cv2.IMREAD_COLOR)
    if img is None:
        print(f"Unable to read image: {p}", file=sys.stderr)
        return 3

    # Convert BGR (OpenCV default) to RGB for zxingcpp
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Restrict to Aztec for speed/precision; remove formats=... to detect all
    results = zxingcpp.read_barcodes(
        img_rgb,
        formats={zxingcpp.BarcodeFormat.AZTEC},
        try_rotate=True,
        try_downscale=True
    )

    if not results:
        print("No Aztec codes found.")
        return 1

    for i, r in enumerate(results, 1):
        print(f"[{i}] Text: {r.text}")
        print(f"     Format: {r.format.name}")
        if r.content_type:
            print(f"     ContentType: {r.content_type.name}")
        if r.ec_level:
            print(f"     EC Level: {r.ec_level}")
        if r.position:
            print(f"     Position: {r.position}")

    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python decode_aztec_image.py <image_path>", file=sys.stderr)
        sys.exit(64)
    sys.exit(decode_image(sys.argv[1]))