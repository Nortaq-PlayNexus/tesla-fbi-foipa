# Discrepancies and limitations

## Mirror versus official host

The FBI Vault listing and view URLs are preserved as catalog provenance. The
acquisition session records HTTP 403 from the direct FBI download route, while
the Internet Archive item supplied three PDF reproductions with matching
expected sizes, valid PDF signatures, and the recorded SHA-256 values. The
repository does not collapse those two provenance facts into a claim of direct
FBI hosting.

## FOIPA/page-count labels

Part 01 contains more than one release/header context. Its opening page says
`File #: 100-2237`, `Pages Reviewed - 160`, and `Pages Released - 160`
(Part 01 PDF p. 1; transcript lines 1–7). A later embedded release header says
127 pages reviewed and 127 pages released (Part 01 PDF p. 162; transcript
lines 8896–8905). An embedded 1980 processing memorandum says that a
29-page subset was processed for disclosure (Part 01 PDF pp. 120–121;
transcript lines 7254–7318). These are retained as separate in-file records;
they are not added together or treated as a single page count for the
three-PDF inventory.

## Custody language changes over time

The 1943 material describes Alien Property Custodian action, sealing, and a
January 26–27 examination. A 1950 FBI memorandum says the Bureau did not
instigate or participate in that examination. A 1979 response likewise says
the effects were impounded by the Office of Alien Property, not the FBI. A
later response says the current whereabouts or condition were unknown and
notes a possibility that materials had been turned over to Sava Kosanovic in
February 1943. These statements address different dates, offices, and levels
of certainty. The repository does not infer a complete chain of custody from
them.

## Page OCR gaps

Part 03 has 64 page images in the acquisition. `raw/p3/pg-43.txt` is
zero-byte, and no `raw/p3/pg-44.txt` exists. The page image for page 43 exists,
but the repository does not invent transcript text for either gap. Because
`part3_full.txt` is a concatenation of existing OCR files, its line numbers
must not be read as a one-line-per-PDF-page scheme.

## Internet Archive text extracts

Among the apparent Internet Archive book extracts preserved by the acquisition,
`ia-FBI-Tesla1_djvu.txt` is non-empty. The two apparent Tesla book extracts
`The-Eye-of-the-Storm_The-Inventions-of-Nikola-Tesla.txt` and
`TheMissingSecretsOfNikolaTesla_2018.txt` are zero bytes. No missing book text
is reconstructed from titles, metadata, or search results.

## OCR and names

The OCR contains obvious recognition errors, altered redactions, broken
columns, and variant spellings such as `Fitzgerald`, `Bergstresser`, and
`Kosanovich`. Research notes preserve the source's uncertainty and use the
PDF page as the authority. A normalized spelling in a note is not a correction
to the underlying transcript.
