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
| `key-documents/*`, `research/*`, `foipa/*` | This repository | Authored research aids | Interpretive/curatorial; always subordinate to the cited PDF render |

The release PDFs are the authority for page content. The transcripts provide
searchable locators only. The staging manifest, source hash log, and preserved
acquisition logs remain distinct from the conclusions in the research notes.
