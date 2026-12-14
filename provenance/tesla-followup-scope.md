# Tesla follow-up source scope

This bounded follow-up preserves the remaining Tesla-named artifacts selected after the original 952-file corpus. Every listed source file is copied byte-for-byte to a distinct destination under `sources/follow-up/`; duplicate content is retained when the local source path differs.

## Included

- The 129 files under `D:/THE JUICE/UAP-public-records-research-2026-12-07/03_Nikola_Tesla_suppressed_inventions_and_advanced_technology/tesla-2026-12-11-essential/`.
- The generated `tesla-2026-12-11-essential.tgz` and `tesla-2026-12-11-renders.tgz` copies at the category root, `C:/Users/PlayNexus`, and `C:/Users/PlayNexus/OneDrive` (six archive files total).
- `C:/Users/PlayNexus/Downloads/Category_Nikola Tesla - Wikimedia Commons.pdf`.
- `C:/Users/PlayNexus/Downloads/Nikola-Tesla_The-Tesla-FBI-Files.pdf`.

Inventory total: 137 files / 573,329,938 bytes; 16 LFS media files and 121 regular files. The durable file-level hashes and source/destination paths are in `tesla-followup-files-manifest.json`.

## Excluded

Unrelated numbered research topics, the existing repository, temporary inventory/recovery receipts, and all files outside the explicit list above remain outside this follow-up.

## Pre-follow-up repair

A fresh clone exposed a pre-existing missing remote LFS object for the already committed path `sources/research/03_Nikola_Tesla_suppressed_inventions_and_advanced_technology/083_Nikola_Tesla_s_confiscated_papers/0649621.pdf` (OID `91bd4b1f...`, 334,969 bytes). The recorded source hash was recovered from the official USPTO endpoint response template, rehashed to the recorded OID, uploaded, and independently downloaded from GitHub before this batch proceeded. The reconstruction receipt is retained outside the repository at the path recorded in the manifest.
