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
| `key-documents/*`, `research/*`, `foipa/*` | This repository | Authored research aids | Interpretive/curatorial; always subordinate to the cited PDF render |

The release PDFs are the authority for page content. The transcripts provide
searchable locators only. The staging manifest, source hash log, and preserved
acquisition logs remain distinct from the conclusions in the research notes.
