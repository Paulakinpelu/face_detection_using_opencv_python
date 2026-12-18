"""Detect faces in a still image with an OpenCV Haar cascade.

Author: Paul Akinpelu (https://paulakinpelu.github.io/)
ORCID: https://orcid.org/0009-0007-4489-5642
Licence: MIT
"""
import argparse
import sys
from pathlib import Path

import cv2


def detect_faces(image, cascade_path):
    cascade = cv2.CascadeClassifier(str(cascade_path))
    if cascade.empty():
        raise SystemExit(f"Could not load cascade classifier: {cascade_path}")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)
    for x, y, w, h in faces:
        cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)
    return faces


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", default="image3.jpg", help="Input image path")
    parser.add_argument("--cascade", default="haarcascade_frontalface_default.xml")
    parser.add_argument("--output", default="output.jpg", help="Annotated output image")
    parser.add_argument("--show", action="store_true", help="Display the result (needs a display)")
    args = parser.parse_args(argv)

    image = cv2.imread(args.image)
    if image is None:
        print(f"Could not read image: {args.image}", file=sys.stderr)
        return 1
    faces = detect_faces(image, Path(args.cascade))
    print(f"Detected {len(faces)} face(s) in {args.image}")
    if not cv2.imwrite(args.output, image):
        print(f"Could not write output: {args.output}", file=sys.stderr)
        return 1
    print(f"Wrote {args.output}")
    if args.show:
        cv2.imshow("Face detection", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
