# Tesla source preservation scope

This manifest records the bounded Tesla corpus added in this upload. It is an
inventory and byte-integrity receipt, not a claim that every associated
allegation is true.

## Included

1. Every file under `D:/THE JUICE/tesla`, preserving its relative path under
   `sources/tesla/`.
2. Every file under these verified Tesla-specific research folders, preserving
   the category-relative path under `sources/research/`:
   - `083_Nikola_Tesla_s_confiscated_papers`
   - `084_Tesla_s_Teleforce_death_ray_proposal`
   - `085_Wardenclyffe_Tower`
   - `086_Tesla_s_alleged_free-energy_suppression`
   - `087_Tesla_s_earthquake_machine_claims`
   - `088_Tesla_s_alleged_communication_with_extraterrestrials`
3. The two standalone Tesla FBI mirror PDFs at the research category root.

The selected source set contains **952 files** totaling
**1,068,587,362 bytes**. **445** media files
are configured for Git LFS; **507** text/metadata
files remain regular Git blobs with byte-preserving attributes.

## Excluded deliberately

- Neighboring non-Tesla topic folders (`089` through `108`).
- Generated `tesla-2026-12-11-essential` and `tesla-2026-12-11-renders`
  packaging archives.
- Category-level files that are not part of the selected Tesla source trees.
- The existing `tesla-fbi-foipa` working tree and its Git metadata.

Before upload, exact SHA-256/size comparison against the 51 files already in
the repository found **141** matching
source files (including intentional duplicates); no destination path
collisions were found. All selected files are still retained locally until
clean-remote verification completes.

See `tesla-all-files-manifest.json` for every source path, destination path,
size, SHA-256, storage mode, and pre-upload exact-content comparison.
