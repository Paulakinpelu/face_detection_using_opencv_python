"""Detect faces in a video with an OpenCV Haar cascade.

Author: Paul Akinpelu (https://paulakinpelu.github.io/)
ORCID: https://orcid.org/0009-0007-4489-5642
Licence: MIT
"""
import argparse
import sys

import cv2


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", nargs="?", default="video1.mp4", help="Input video path")
    parser.add_argument("--webcam", action="store_true", help="Use webcam 0 instead of a file")
    parser.add_argument("--cascade", default="haarcascade_frontalface_default.xml")
    parser.add_argument("--output", default="", help="Optional annotated output video (.mp4)")
    parser.add_argument("--max-frames", type=int, default=0, help="Stop after N frames (0 = all)")
    parser.add_argument("--show", action="store_true", help="Display frames (needs a display)")
    args = parser.parse_args(argv)

    cascade = cv2.CascadeClassifier(args.cascade)
    if cascade.empty():
        print(f"Could not load cascade classifier: {args.cascade}", file=sys.stderr)
        return 1
    capture = cv2.VideoCapture(0 if args.webcam else args.video)
    if not capture.isOpened():
        print("Could not open video source", file=sys.stderr)
        return 1
    writer = None
    frames = 0
    total_faces = 0
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)
            total_faces += len(faces)
            for x, y, w, h in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            if args.output and writer is None:
                height, width = frame.shape[:2]
                fps = capture.get(cv2.CAP_PROP_FPS) or 25.0
                writer = cv2.VideoWriter(args.output, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
            if writer is not None:
                writer.write(frame)
            frames += 1
            if args.show:
                cv2.imshow("Face detection", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
            if args.max_frames and frames >= args.max_frames:
                break
    finally:
        capture.release()
        if writer is not None:
            writer.release()
        if args.show:
            cv2.destroyAllWindows()
    print(f"Processed {frames} frame(s); detected {total_faces} face instance(s)")
    return 0 if frames else 1


if __name__ == "__main__":
    raise SystemExit(main())
