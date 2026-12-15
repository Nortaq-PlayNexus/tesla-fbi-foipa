# Source register

This register separates retained source material from derived research aids.

| Repository path | Local origin | Handling | Evidence status |
| --- | --- | --- | --- |
| `release/Nikola_Tesla_Part_01.pdf` | `~/tesla/raw/Nikola_Tesla_Part_01.pdf` | Byte-for-byte copy | Primary scan/release record; mirror provenance documented |
| `release/Nikola_Tesla_Part_02.pdf` | `~/tesla/raw/Nikola_Tesla_Part_02.pdf` | Byte-for-byte copy | Primary scan/release record; mirror provenance documented |
| `release/Nikola_Tesla_Part_03_Final.pdf` | `~/tesla/raw/Nikola_Tesla_Part_03_Final.pdf` | Byte-for-byte copy | Primary scan/release record; mirror provenance documented |
| `release/SHA256SUMS` | Generated in this repository | Hash manifest for copied PDFs | Derived verification record |
| `transcripts/part1_full.txt` | `~/tesla/text/part1_full.txt` | Byte-for-byte copy | Machine OCR; unverified |
| `transcripts/part2_full.txt` | `~/tesla/text/part2_full.txt` | Byte-for-byte copy | Machine OCR; unverified |
| `transcripts/part3_full.txt` | Existing `~/tesla/raw/p3/pg-*.txt` | Lexical filename-order concatenation only | Machine OCR; page 43 is zero-byte and page 44 has no source OCR file |
| `transcripts/pp55-59.txt` | `~/tesla/text/pp55-59.txt` | Byte-for-byte copy | Focused machine OCR; unverified |
| `transcripts/ia-FBI-Tesla1_djvu.txt` | `~/tesla/text/ia-FBI-Tesla1_djvu.txt` | Byte-for-byte copy | Separate Internet Archive/DoD extract; not part of the three PDFs |
| `logs/*` | `~/tesla/logs/*` | Preserved copies of acquisition logs and captures | Provenance and discovery records; not all are source documents |
| `sources/discoveries/2026-12-14/internet-archive/6282555-100-hq-2237/6282555_100-HQ-2237.pdf` | Internet Archive item `6282555-100-hq-2237` (third-party upload) | Byte-for-byte copy; Git LFS | 174-page scan (`NW 48747`, DocId `32990902`); byte-identical to the official NARA object for file unit NAID `16562366`; IA source location remains distinct |
| `sources/discoveries/2026-12-14/internet-archive/6282555-100-hq-2237/6282555_100-HQ-2237_ EBF_Serial8.pdf` | Same Internet Archive item | Byte-for-byte copy; Git LFS | 2-page serial-8 scan; byte-identical to official NARA file unit NAID `16562367`; source location remains distinct |
| `sources/discoveries/2026-12-14/internet-archive/6282555-100-hq-2237/item-metadata.json` | Internet Archive metadata endpoint | Exact response copy | Catalogue metadata; untrusted as to content claims |
| `sources/discoveries/2026-12-14/internet-archive/6282555-100-hq-2237/derived/ocr/*` | Internet Archive OCR and local OCR | Machine-generated text | Derived, unverified locators; never a substitute for the PDF page |
| `sources/discoveries/2026-12-14/nara/6282555-100-hq-2237/6282555_100-HQ-2237.PDF` | Official NARA digital object, file unit NAID `16562366` | Byte-for-byte copy; Git LFS | Official NARA source PDF; same bytes as the separately preserved Internet Archive path |
| `sources/discoveries/2026-12-14/nara/6282555-100-hq-2237/6282555_100-HQ-2237_%20EBF_Serial8.PDF` | Official NARA digital object, file unit NAID `16562367` | Byte-for-byte copy; Git LFS | Official NARA serial-8 source PDF; same bytes as the separately preserved Internet Archive path |
| `provenance/nara-6282555-100-hq-2237-records/*` | Official NARA proxy responses | Byte-for-byte archival-source cache envelopes | Catalogue records and search evidence; not inspected document pages |
| `provenance/tesla-nara-6282555-100-hq-2237-files-manifest.json` | Generated from NARA fetch receipts and local rehashes | Derived verification manifest | Distinct NARA URLs, receipts, response/cache hashes, media hashes, and byte-comparison results |
| `sources/discoveries/2026-12-15/nara/2786427-fdr-of5226/567634_062.pdf` | Official NARA digital object, NAID `2786427`, object filename `567634_062.pdf` | Byte-for-byte copy; Git LFS | Official NARA FDR Presidential Library source PDF; image-only; catalogue relationship preserved |
| `sources/discoveries/2026-12-15/nara/219777062-laboratory/306-PSA-56-08709_001.jpg` and `306-PSA-56-08709_002.jpg` | Official NARA digital objects, still-picture item NAID `219777062` | Byte-for-byte copies; Git LFS | Official NARA JPG derivatives; catalogue item and object filenames preserved |
| `sources/discoveries/2026-12-15/nara/219777063-laboratory/306-PSA-56-08712_001.jpg` and `306-PSA-56-08712_002.jpg` | Official NARA digital objects, still-picture item NAID `219777063` | Byte-for-byte copies; Git LFS | Official NARA JPG derivatives; catalogue item and object filenames preserved |
| `sources/discoveries/2026-12-15/pbs-weta/dae4ebfe_ax_d_tesla_retroreport_youtube_packaged-16x9-mp4-2500k.mp4` | PBS/WETA landing-page-declared MP4 redirect | Byte-for-byte copy; Git LFS; original CDN filename retained | Institutional video source; direct delivery receipt and dynamic CDN URL preserved |
| `provenance/official-sources-2026-12-15-records/nara-*.json` | Official NARA proxy/search responses | Exact response copies | Catalogue/search provenance; not substitutes for inspected document or image content |
| `provenance/official-sources-2026-12-15-records/pbs-weta-american-experience-tesla-and-wireless-charging.html` | WETA/PBS landing page | Exact saved response copy | Institutional source metadata and MP4 redirect; not a primary historical record |
| `provenance/official-sources-2026-12-15-records/pbs-weta-fetch-receipt.json` | Generated from the direct PBS/WETA HTTP staging response | Provenance receipt | Response URLs, status, headers where captured, local byte/hash measurements, and media inspection metadata |
| `provenance/tesla-official-sources-2026-12-15-files-manifest.json` | Generated from catalogue receipts and local rehashes | Derived verification manifest | Distinct NARA/PBS source locations, receipts, catalogue records, storage modes, sizes, and hashes |
| `provenance/alien-property-search-2026-12-15-records/*` | Official NARA proxy catalogue/search responses fetched during the bounded Alien Property lead search | Exact response copies; regular files | Catalogue and search provenance only; no scanned document pages or digital objects were identified |
| `provenance/alien-property-search-2026-12-15-manifest.json` | Generated from the bounded NARA Alien Property search receipts and local rehashes | Derived search manifest | Query URLs, receipt IDs, response hashes, catalogue roles, and evidence boundaries |
| `provenance/alien-property-index-search-2026-12-16-records/*` | Official NARA proxy catalogue/search responses fetched while following RG 131 finding aids and index-card routes | Exact response copies; regular files | Catalogue and bounded zero-hit search evidence; paper/card holdings only in the preserved records; no inspected cards or scans |
| `provenance/alien-property-index-search-2026-12-16-manifest.json` | Generated from the 2026-12-16 index-route fetch receipts and local rehashes | Derived search manifest | Distinct catalogue/search URLs, receipt IDs, response hashes, physical-route notes, and evidence boundaries |
| `research/alien-property-index-search-2026-12-16.md` | Authored from the preserved NARA responses and receipt manifest | Interpretive research note | Bounded catalogue interpretation; not evidence that a Tesla card or underlying file exists |
| `foipa/nara-textual-reference-request-2026-12-16.md` | Authored unsent draft based on the in-file release references and official NARA catalogue leads | Research aid; not submitted | Draft request only; no agency receipt, response, or archival finding is claimed |
| `key-documents/*`, `research/*`, `foipa/*` | This repository | Authored research aids | Interpretive/curatorial; always subordinate to the cited PDF render |

The release PDFs are the authority for page content. The transcripts provide
searchable locators only. The staging manifest, source hash log, and preserved
acquisition logs remain distinct from the conclusions in the research notes.
