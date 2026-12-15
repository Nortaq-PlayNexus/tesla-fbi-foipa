# Tesla FBI FOIPA release research repository

This is a navigable, provenance-first copy of a verified three-part FBI Vault
release concerning Nikola Tesla. The central research question is what the
records document about the custody, examination, copying, and disposition of
Tesla's estate after his death in January 1943. The repository does **not**
assume that every allegation in an FBI record is true, and it does not turn
the 1957 flying-saucer newsletter into the main subject.

## Start here

- [`INVENTORY.md`](INVENTORY.md) — generated PDF inventory, page counts, sizes,
  and hashes.
- [`release/`](release/) — byte-for-byte copies of the three acquired PDFs and
  the repository release manifest.
- [`transcripts/README.md`](transcripts/README.md) — machine-OCR boundaries,
  limitations, and transcript navigation.
- [`key-documents/`](key-documents/) — short research aids pointing to
  document pages and transcript lines.
- [`research/findings.md`](research/findings.md) — bounded findings and
  evidence distinctions.
- [`research/official-sources-2026-12-15.md`](research/official-sources-2026-12-15.md)
  — the latest NARA/PBS discovery note and evidence boundaries.
- [`research/alien-property-nara-search-2026-12-15.md`](research/alien-property-nara-search-2026-12-15.md)
  — the bounded RG 131 / Alien Property catalogue search and unresolved leads.
- [`research/alien-property-index-search-2026-12-16.md`](research/alien-property-index-search-2026-12-16.md)
  — the follow-up paper/card index routes and bounded zero-hit searches.
- [`research/open-questions.md`](research/open-questions.md) — unresolved
  archival leads.
- [`foipa/`](foipa/) — a record ledger plus clearly labelled, unsent
  follow-up request drafts.
- [`foipa/nara-textual-reference-request-2026-12-16.md`](foipa/nara-textual-reference-request-2026-12-16.md)
  — an unsent NARA Textual Reference request draft.
- [`provenance/`](provenance/) — acquisition, source, and discrepancy notes.
- [`logs/`](logs/) — preserved acquisition logs and source metadata.
- [`sources/discoveries/`](sources/discoveries/) — separately sourced discovery
  batches with their own provenance manifests.

## Source and preservation boundary

The authoritative local acquisition was `~/tesla` on 2026-12-11. Files were
copied, never moved. The repository PDFs retain the recorded SHA-256 values
from `logs/hashes.txt`; the three release URLs and the acquisition sequence
are recorded in [`provenance/acquisition.md`](provenance/acquisition.md).
The acquisition directory itself is not a dependency for reading this
repository.

A later discovery batch (2026-12-14) preserves a third-party Internet Archive
upload of an FBI Headquarters file, `100-2237`, together with its exact item
metadata and clearly separated machine-OCR derivatives. Official NARA proxy
records now identify the source series as NAID `6282555` and the two matching
file units as NAIDs `16562366` and `16562367`. The official NARA digital-object
copies and catalogue responses are preserved separately, without collapsing the
NARA and Internet Archive source locations. See
[`provenance/nara-6282555-100-hq-2237-verification.md`](provenance/nara-6282555-100-hq-2237-verification.md)
and the original batch scope record
[`provenance/tesla-discovery-2026-12-14-6282555-100-hq-2237-scope.md`](provenance/tesla-discovery-2026-12-14-6282555-100-hq-2237-scope.md).

The OCR is machine-generated and unverified. A transcript line is a locator,
not a substitute for the scanned page. Any quotation used in research must be
checked against a render of the cited PDF page. Renders are deliberately not
committed; [`METHOD.md`](METHOD.md) gives the reproducible render/OCR command.

A second bounded official-source batch (2026-12-15) preserves NARA FDR file
unit NAID `2786427`, NARA still-picture items NAIDs `219777062` and `219777063`,
and an institutional PBS/WETA Tesla video. Their source bytes, catalogue
responses, and direct-HTTP receipt are kept separate under
[`sources/discoveries/2026-12-15/`](sources/discoveries/2026-12-15/) and
[`provenance/official-sources-2026-12-15-records/`](provenance/official-sources-2026-12-15-records/).
The batch is context material; it does not alter the repository's evidence
boundaries or establish the truth of claims about Tesla.

## Evidence language

Repository notes distinguish:

- **Documented** — directly visible in a cited record or metadata item.
- **Reported** — a record attributes the statement to an informant, official,
  author, or other source.
- **Inferred** — a bounded interpretation drawn from multiple records.
- **Unverified** — a lead, allegation, OCR reading, or unresolved possibility.

The repository is research infrastructure, not a finding that Tesla's
unpublished inventions were suppressed, used, or recovered.
