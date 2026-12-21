# Face Detection using OpenCV (Python)

Author: **Paul Akinpelu** (Burton, United Kingdom)

- Homepage: https://paulakinpelu.github.io/
- Google Scholar: https://scholar.google.com/citations?user=SHcDA0QAAAAJ&hl=en
- ORCID: https://orcid.org/0009-0007-4489-5642
- ResearchGate: https://www.researchgate.net/profile/Paul-Akinpelu
- Academia.edu: https://salford.academia.edu/PaulAkinpelu

## Overview

Haar-cascade face detection with OpenCV, for still images and video. The scripts run headlessly by default (they write an annotated output file) and can optionally display a window with `--show`.

## Repository structure

| Path | Description |
|---|---|
| `face_detection.py` | Detect faces in a still image |
| `face_detection_video.py` | Detect faces in a video file (or webcam with `--webcam`) |
| `haarcascade_frontalface_default.xml` | Haar cascade classifier |
| `image1.jpg`, `image2.jpg`, `image3.jpg` | Sample images |
| `video1.mp4`, `video2.mp4` | Sample videos |
| `requirements.txt` | Python dependencies |
| `CITATION.cff` | Citation metadata |

## How to run

```bash
pip install -r requirements.txt
python face_detection.py image3.jpg --output output.jpg
python face_detection_video.py video1.mp4 --output output.mp4 --max-frames 100
```

Add `--show` to display the result in a window (requires a display).

## Results

| Item | Stated result |
|---|---|
| Detection method | Haar cascade (`haarcascade_frontalface_default.xml`) |
| Sample inputs | 3 images, 2 videos (listed above) |
| Quantitative results | _To be added — no metric values were stated in this repository; none have been invented._ |

## Citation

Please cite this software using `CITATION.cff`, or:

```bibtex
@software{akinpelu_face_detection_opencv,
  author = {Akinpelu, Paul},
  title = {Face Detection using OpenCV (Python)},
  url = {https://github.com/Paulakinpelu/face_detection_using_opencv_python}, doi = {10.5281/zenodo.25366773}
}
```

## Licence

MIT — see `LICENSE`.

## Open in Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Paulakinpelu/face_detection_using_opencv_python/blob/main/face_detection_colab.ipynb)

Save back from Colab with **File → Save a copy in GitHub** to this repository, so GitHub remains the single source of truth and duplicate Drive copies are avoided.

## Publication

- Word count: 616 words
- Coding: included
- Visualisations: included

Word count visualisation (stated data only):

```text
616 words | ████████████████████████████████████████████████
```

### Reference (APA 7th edition)

Akinpelu, P. (2026). *Face detection using OpenCV in Python: A tested headless command-line implementation* [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25366773

## ♥ Support

[![♥ Support](https://img.shields.io/badge/%E2%99%A5_Support-Paulakinpelu-ea4aaa?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Paulakinpelu)

If this project helps you, please consider sponsoring @Paulakinpelu on GitHub Sponsors.
