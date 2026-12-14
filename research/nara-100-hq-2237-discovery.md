# Bounded note: NARA-linked FBI HQ file 100-2237 discovery

Source: `sources/discoveries/2026-12-14/internet-archive/6282555-100-hq-2237/`
(third-party Internet Archive upload; see the scope record in `provenance/`).
This note records what an OCR inspection shows; it does not treat the OCR as
authoritative.

## Observed

- The main PDF has 174 pages and no embedded text. Its page stamps read
  `NW 48747` and `DocId 32990902`. The OCR contains repeated references to FBI
  Headquarters file `100-2237` and to `Bufile 100-2237`.
- The OCR spans material dated from 1940 into the 1980s–1990s: a 1940 letter
  about Tesla and the New York Times article, the January 1943 custody
  teletype, 1945 storage material, the 1950 Manhattan Storage microfilm memo,
  1955–56 correspondence about Tesla’s missing Edison medal, later FOIPA/DOJ
  correspondence, and excerpts from published Tesla biographies.
- Serial 8 (2 pages) is the 1957 “Interplanetary Sessions Newsletter” by
  Margaret and John Storm. It is a distinct source location for material
  already represented in the release.
- Page-level overlap with the preserved three-part release, measured as
  sampled six-word shingle containment: 76 of 174 pages scored at or above
  25%, and 98 pages below. The highest page score was about 89%. This is a
  heuristic, not proof that any page is an exact duplicate.

## Official NARA resolution

- The official NARA proxy record for NAID `6282555` identifies the series
  *Classification 100 (Domestic Security) Headquarters Case Files*, created by
  the FBI, with inclusive dates 1939–1997.
- An exact-title search resolves two Tesla file units: NAID `16562366`,
  `HQ [Washington DC] -100-2237 [Classification-Domestic Security] [Nikola
  Tesla]`, and NAID `16562367`, the corresponding `(EBF 8)` file unit.
- Their official digital-object URLs return the same bytes as the two
  preserved Internet Archive PDFs. The NARA copies, catalogue responses, fetch
  receipts, and comparison hashes are preserved in
  [`../provenance/nara-6282555-100-hq-2237-verification.md`](../provenance/nara-6282555-100-hq-2237-verification.md).

This resolves the former catalogue-linkage uncertainty. It does not convert
the Internet Archive upload into an official upload: the NARA and Internet
Archive URLs remain distinct provenance paths, even where their bytes are
identical.

## Not established

- The pre-digitization custody chain or the authenticity of every statement in
  the scans. The NARA record establishes catalogue identity and digital-object
  availability, not the truth of allegations.
- That the machine OCR is accurate. The scanned PDF page remains authoritative.
- Any conclusion about suppression, possession, or recovery of Tesla’s
  inventions. The file is largely inquiry and correspondence material, and its
  OCR is noisy.

## Next checks

1. Compare the candidate’s pages against the release page by page with
   rendered images, not OCR alone; the byte identity is established, but
   page-set overlap and ordering remain a separate research question.
2. Inspect the post-1980 records (the OCR mentions 1981, 1983, 1987, 1991,
   1995) against the official NARA scan and the release to determine whether
   any correspondence is absent from the three-part release.
