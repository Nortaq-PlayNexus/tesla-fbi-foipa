# Render reconciliation: NARA-linked FBI file `100-2237`

This derived note records the rendered-page comparison requested after the
official NARA linkage was resolved. It does not alter the source PDFs or
promote OCR into authoritative text.

## Method

The official NARA PDF
`sources/discoveries/2026-12-14/nara/6282555-100-hq-2237/6282555_100-HQ-2237.PDF`
is 174 image-only pages (SHA-256
`de065fb3d90b51f3de45a9b2ec73a7a076b2a51502fc272b80c31cfc0a97cdae`). The
three release PDFs were rendered alongside it with:

```text
pdftoppm -jpeg -scale-to 900 -jpegopt quality=65 SOURCE.pdf OUTPUT/page
```

The render directories were temporary and remain outside the repository. The
existing page-separated machine OCR was used to locate candidate pages; the
comparisons below were checked against the rendered page images. The
six-word-shingle result remains a discovery heuristic: 76 of 174 candidate
pages scored at or above 25% sampled-shingle containment, while 98 scored
below. That statistic is not a page-identity or byte-identity result.

## Correspondence-page reconciliation

The following visually checked mappings reconcile the post-1979 material that
could otherwise look like a new addition to the NARA scan:

| NARA/100-2237 candidate page | Release location | Rendered observation |
| ---: | --- | --- |
| 143 | Part 01 p. 120 | August 6, 1979 FBI response stating that Alien Property, not the FBI, impounded the effects |
| 144 and 147 | Part 01 p. 121 | Two scan/layout variants of the February 25, 1980 FOIA-preprocessing memorandum; the release contains a corresponding redacted/processed copy |
| 148 | Part 01 p. 124 | February 9, 1981 Department of Defense memorandum requesting access |
| 149 | Part 01 p. 125 | March 10, 1981 FBI response |
| 151 | Part 01 p. 126 | March 20, 1981 response describing the 1943 examination and FBI non-participation |
| 152 | Part 01 p. 127 | Continuation of the March 20, 1981 response, including the Manhattan Storage and microfilm passage |
| 150 | Part 01 p. 128 | Short note concerning the February 2, 1982 inquiry; the candidate places this page before its chronological neighbors |
| 153 | Part 01 p. 129 | April 7, 1981 Department of Defense thank-you letter |
| 154–155 | Part 01 pp. 130–131 | July 21, 1981 outside inquiry and its continuation |
| 168 | Part 01 p. 132 | August 7, 1981 Roger S. Young response |
| 169–172 | Part 01 pp. 133–136 | August 18, 1983 Cincinnati teletype and continuation concerning WPAFB inquiries |
| 173–174 | Part 01 pp. 137–138 | Book-promotion/excerpt pages attached to the teletype, not additional FBI correspondence |

The candidate sequence is therefore not the release sequence: for example,
candidate page 150 contains the release's p. 128 note before candidate pages
151–152 contain release pp. 126–127. The candidate also retains duplicate
variants and additional book or administrative pages. Release page numbers
must not be inferred from NARA candidate page numbers.

## Result

The rendered comparison finds no post-1980 correspondence in the inspected
candidate range that is absent from the three-part release. It does identify
different ordering and duplicate/alternate scans, so the candidate remains a
distinct source path even where a page's visible content overlaps the release.
The 1987, 1991, and 1995 markings visible on some candidate pages are
processing/declassification or mail-room stamps on older records, not evidence
of newly authored correspondence in those years.

This comparison does not establish that every one of the 174 pages is an exact
duplicate of a release page. Low-information pages, duplicate scans, source
insertions, OCR errors, and different crop/resolution choices make the
heuristic page-set statistic unsuitable for a one-to-one identity claim.
