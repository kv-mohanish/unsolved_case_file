# Unsolved Case File

A static fictional mystery exercise and organiser document archive. The existing six HTML documents are preserved as provided; the quality follow-up adds a navigable document library.

## Run locally

Python 3 is sufficient, with no package installation:

```sh
python -m http.server 8000
```

Visit http://localhost:8000. The library works with JavaScript disabled. Existing documents may use remote fonts (network optional).

## Spoiler and sharing guidance

This is an organiser archive, not an access-controlled participant portal. CaseReport.html and result.html include organiser-only material. The existing public repository exposes those files directly, regardless of whether links are collapsed. Do not distribute the archive to players; prepare and review participant-safe copies separately.

## Verify

```sh
python -m unittest discover -s tests
```
