# Acquisition provenance

**Acquisition date recorded by the working set:** 2026-12-11
**Authoritative local acquisition root:** `/c/Users/PlayNexus/tesla`
**Staging provenance:** `03_Nikola_Tesla_suppressed_inventions_and_advanced_technology/083_Nikola_Tesla_s_confiscated_papers/MANIFEST.json`

## What was acquired

The FBI Vault listing captured in [`../logs/vault.html`](../logs/vault.html)
identifies three records:

1. *Nikola Tesla Part 01*
2. *Nikola Tesla Part 02*
3. *Nikola Tesla Part 03 (Final)*

The recorded FBI Vault view and download routes are:

| Part | FBI Vault metadata/view | FBI Vault download route |
| --- | --- | --- |
| 01 | `https://vault.fbi.gov/nikola-tesla/Nikola%20Tesla%20Part%2001/view` | `https://vault.fbi.gov/nikola-tesla/Nikola%20Tesla%20Part%2001/at_download/file` |
| 02 | `https://vault.fbi.gov/nikola-tesla/Nikola%20Tesla%20Part%2002/view` | `https://vault.fbi.gov/nikola-tesla/Nikola%20Tesla%20Part%2002/at_download/file` |
| 03 (Final) | `https://vault.fbi.gov/nikola-tesla/Nikola%20Tesla%20Part%2003%20%28Final%29/view` | `https://vault.fbi.gov/nikola-tesla/Nikola%20Tesla%20Part%2003%20%28Final%29/at_download/file` |

The acquisition log records that the direct FBI route returned HTTP 403 during
the acquisition run. The three local PDFs were instead obtained and validated
as Internet Archive reproductions from item
`nikola-tesla-fbi-files`. The staging manifest records the Internet Archive
URLs, HTTP 200 responses, expected byte counts, PDF signatures, and the same
SHA-256 values retained in [`../logs/hashes.txt`](../logs/hashes.txt). The
repository therefore describes these as **FBI Vault release records retained
through a validated mirror reproduction**, not as a claim that the local bytes
were directly served by the FBI on 2026-12-11.

## Copy boundary

The repository was created by copying files from the authoritative acquisition.
No source file in `~/tesla/raw/` or `~/tesla/text/` was moved, renamed, rewritten,
re-encoded, or timestamp-adjusted. The release PDFs and the two complete
transcripts retain their source bytes. The Part 03 transcript is a documented
concatenation of the existing page OCR files rather than a replacement OCR
pass. Render images are not included; see [`../METHOD.md`](../METHOD.md).

## Reproducibility records

- [`../logs/hashes.txt`](../logs/hashes.txt) — source SHA-256 manifest.
- [`../release/SHA256SUMS`](../release/SHA256SUMS) — hashes of the copied
  release PDFs.
- [`../logs/session.log`](../logs/session.log) — preserved acquisition
  commands, responses, and verification history.
- [`../logs/p1view.html`](../logs/p1view.html) and
  [`../logs/vault.html`](../logs/vault.html) — preserved FBI metadata/listing
  captures.
- [`../INVENTORY.md`](../INVENTORY.md) — generated from the hash log and
  `pdfinfo`.

The repository has no configured Git remote. A future publisher must choose a
remote explicitly; the exact push form is
`git -C /c/Users/PlayNexus/repo/tesla-fbi-foipa push -u <REMOTE> main`.
