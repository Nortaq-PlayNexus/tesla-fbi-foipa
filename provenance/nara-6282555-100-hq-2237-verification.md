# NARA verification: FBI file `100-2237`

This supplement resolves the catalogue linkage for the bounded discovery
batch preserved from Internet Archive item
[`6282555-100-hq-2237`](https://archive.org/details/6282555-100-hq-2237).
The Internet Archive upload remains a distinct third-party source location.
The official NARA catalogue records, direct digital-object responses, and
archival fetch receipts are preserved separately from the scans and from the
OCR derivatives.

## Catalogue resolution

The official NARA proxy response for NAID `6282555` identifies the series:

- **Title:** `Classification 100 (Domestic Security) Headquarters Case Files`
- **Level:** series
- **Creator:** Department of Justice. Federal Bureau of Investigation
- **Dates:** 1939–1997
- **Record group:** 65, `Records of the Federal Bureau of Investigation`

The exact-title search and the two child-record responses resolve the candidate
files:

| NARA file unit | Official title | Digital object | Preserved record |
| ---: | --- | --- | --- |
| `16562366` | `HQ [Washington DC] -100-2237 [Classification-Domestic Security] [Nikola Tesla]` | object `177392008`, `6282555_100-HQ-2237.PDF` | [`file-unit-16562366.json`](nara-6282555-100-hq-2237-records/file-unit-16562366.json) |
| `16562367` | `HQ [Washington DC] -100-2237 (EBF 8) [Classification-Domestic Security] [Nikola Tesla]` | object `177392009`, `6282555_100-HQ-2237_%20EBF_Serial8.PDF` | [`file-unit-16562367.json`](nara-6282555-100-hq-2237-records/file-unit-16562367.json) |

The series response, bounded descendant search, and exact-title search are
preserved in [`nara-6282555-100-hq-2237-records/`](nara-6282555-100-hq-2237-records/).
The file-level receipt and hash register is
[`tesla-nara-6282555-100-hq-2237-files-manifest.json`](tesla-nara-6282555-100-hq-2237-files-manifest.json).

## Official digital objects

The two direct NARA media responses were HTTP 200 and were copied byte-for-byte
under their catalogue object filenames:

| NARA file unit | Repository path | Bytes | SHA-256 |
| ---: | --- | ---: | --- |
| `16562366` | `sources/discoveries/2026-12-14/nara/6282555-100-hq-2237/6282555_100-HQ-2237.PDF` | 9,582,807 | `de065fb3d90b51f3de45a9b2ec73a7a076b2a51502fc272b80c31cfc0a97cdae` |
| `16562367` | `sources/discoveries/2026-12-14/nara/6282555-100-hq-2237/6282555_100-HQ-2237_%20EBF_Serial8.PDF` | 125,508 | `c6893410027c92324fd0e1c48e4f149aa69f2811e7d0aecc8c7004df982ec254` |

Each hash and size exactly matches the corresponding Internet Archive copy.
This establishes that the preserved scan bytes are also available as official
NARA digital objects. It does not collapse the NARA and Internet Archive
provenance paths.

The NARA file-unit metadata returned `objectFileSize` as `1234` for both
objects. That catalogue field is retained in the preserved responses but is
not used as the byte count; the direct HTTP responses, local rehashes, and
Internet Archive comparison provide the verified sizes above.

## Evidence boundaries

- The catalogue records establish the series, file-unit titles, ancestor
  relationship, and official digital-object URLs.
- The scans are preserved source bytes. Their OCR files remain machine
  derivatives and are not authoritative.
- A catalogue relationship or a document's allegation does not prove the
  allegation's truth, suppression, confiscation, or later custody.
- The page-overlap and rendered-page work remains a comparison of the
  candidate scan with the separate three-part release; it is not a claim that
  the releases have identical page sets.
