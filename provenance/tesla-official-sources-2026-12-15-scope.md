# Official-source discovery batch: 2026-12-15

This bounded batch preserves five official National Archives digital objects
and one institutional PBS/WETA video delivery. It is separate from the
three-part FBI Vault release and from the 2026-12-14 Internet Archive/NARA
`100-2237` batch. Source locations, catalogue records, inspected documents, and
derived notes remain distinct.

## Discovery route

The NARA route began with the available-online search for `Nikola Tesla`. The
saved response reported 320 results and is preserved as
[`nara-search-nikola-tesla-available-online.json`](official-sources-2026-12-15-records/nara-search-nikola-tesla-available-online.json).
The selected NARA records were then fetched through the official catalogue
proxy and their digital objects were downloaded directly from
`catalog.archives.gov`. Receipt IDs, response-cache paths, local sizes, and
hashes are in the
[file manifest](tesla-official-sources-2026-12-15-files-manifest.json).

## NARA textual record

NAID `2786427`, **OF 5226: Tesla, Dr. Nikola 1943**, is a file-unit record in
the Franklin D. Roosevelt President's Official Files series (NAID `567634`),
Franklin D. Roosevelt Library collection (NAID `567625`). Its catalogue record
identifies PDF object `661864177`, filename `567634_062.pdf`, and an unrestricted
access status. The preserved PDF is 556,507 bytes and has seven image-only
pages. Its catalogue record and the source PDF are not interchangeable:

- the catalogue response is preserved at
  `provenance/official-sources-2026-12-15-records/nara-2786427-record.json`;
- the source bytes are preserved at
  `sources/discoveries/2026-12-15/nara/2786427-fdr-of5226/567634_062.pdf`;
- temporary OCR was used only to navigate the scan and is not committed.

The catalogue description establishes the title, record level, collection
relationships, object filename, and availability. It does not by itself
establish the truth of statements visible in the scan.

## NARA photographs

NAIDs `219777062` and `219777063` are separate NARA still-picture items with
the same catalogue title, **Photograph of Nikola Tesla, American Inventor, in
His Laboratory**. Their original-caption field says “Nikola Tesla, American
Inventor, in his laboratory.” The records place them in Record Group 306,
*Records of the U.S. Information Agency*, under the series *Master File
Photographs of U.S. and Foreign Personalities, World Events, and American
Economic, Social, and Cultural Life* (series NAID `541937`). The local
identifiers are `306-PSA-56-8709` and `306-PSA-56-8712`.

Each catalogue item exposes two JPG objects: a 300-pixel-wide derivative and a
larger derivative. All four catalogue object filenames and bytes are preserved
under their respective NAID directories. They are retained as catalogue-linked
derivatives; this batch does not assert that the four files represent four
distinct photographic sittings. NARA records state that copyright restrictions
may apply even though access is unrestricted.

## PBS/WETA video

The institutional video is the official WETA landing page
[`American Experience | Nikola Tesla and Wireless Charging`](https://watch.weta.org/video/american-experience-tesla-and-wireless-charging/).
The saved page identifies the PBS canonical URL, title, description
“Nikola Tesla pioneered Wireless power 100 years ago,” and an MP4 delivery
profile `mp4-2500k-16x9`. The exact landing-page response is preserved
separately from the video bytes.

The MP4 was fetched from the page's explicit PBS redirect without
transcoding. The original CDN delivery filename is retained at
`sources/discoveries/2026-12-15/pbs-weta/dae4ebfe_ax_d_tesla_retroreport_youtube_packaged-16x9-mp4-2500k.mp4`.
The redirect returned HTTP 200 and a CDN URL with 46,784,980 bytes. The local
SHA-256 is
`a4f16c44fe6a5924bdf513a592bd0e23a74ce2ef9e916a834b7559eabb873790`.
`ffprobe` identifies H.264 High video at 1280x720, AAC-LC audio, and a
147.84-second container duration. The redirect's CDN session identifier can
change; the requested redirect, observed final URL, response headers, saved
landing page, and hashes are recorded in
[`pbs-weta-fetch-receipt.json`](official-sources-2026-12-15-records/pbs-weta-fetch-receipt.json).

This is an institutional broadcaster source and an editorial video, not a
primary FBI or NARA record. Its description and programme framing are source
metadata, not proof of a historical claim.

## Preserved file boundary

The batch contains twelve manifest-listed files totaling 51,611,282 bytes:
six source media files in Git LFS and six regular provenance records. The
complete path, URL, receipt, response, storage, evidence-status, size, and
SHA-256 register is
[`tesla-official-sources-2026-12-15-files-manifest.json`](tesla-official-sources-2026-12-15-files-manifest.json).

No rendered pages, temporary OCR, thumbnails generated locally, or transformed
video derivatives are committed.

## Evidence boundary

- NARA catalogue fields document catalogue identity and digital-object
  relationships; they do not prove every caption, allegation, or historical
  interpretation.
- A NARA still-picture item title and caption do not independently establish
  the photograph's exact date, photographer, or original chain of custody.
- The FDR PDF remains an image-only source scan. Any quotation must be checked
  against a rendered page.
- The PBS/WETA video is preserved for institutional context and media
  reference, not as corroboration of the FBI custody record or of claims about
  Tesla's inventions.
