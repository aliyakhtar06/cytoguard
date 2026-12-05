# Reproduce the evaluation

Use Python 3.13.5, dependencies pinned in requirements.txt and requirements-test.txt. The static site needs no installed dependencies. On a local machine, open standalone.html or serve the repository via a static web server. On GitHub Pages use index.html. No credentials or API keys required.

```sh
python -m pip install -r requirements.txt -r requirements-test.txt
python -m playwright install chromium
python train.py --all-cases
python audit.py
python package.py
python test_browser.py
python test_extended.py
python package.py
```

The exact expected primary output is 4/0/0 missed/false-positive/deferred for 0.50, 1/3/0 for 0.20, 1/0/6 for deferral. Browser max absolute difference from Python must be below 1e-12. Model and split hashes in audit.json permit comparison. Different software versions may introduce small floating-point variation. test_extended.py expects the bundled benchmark values; do not silently change them to make tests pass. The same split is used in the original and extended audit. test_report.json is a local test report, not a claimed externally run CI badge.

Data license is CC BY 4.0; retain attribution in redistributed exports. No raw FNA images are included. Rebuild the standalone file after edits. Demo capture source record_demo.py requires Chromium, Xvfb, FFmpeg and eSpeak on Linux. The supplied MP4 is a continuous browser capture with automated interactions and synthetic narration, not a recording of the entrant's voice.
