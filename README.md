# International French audio

The [French learning app](https://french.doctornova.net) downloads International French
lesson and flashcard recordings from this repository's GitHub Pages site. Open
**Settings → Pronunciation audio** to download the latest compatible release.
The pronunciation guide uses the same index and pack. The original recordings and cleanup
provenance for the migrated guide are kept in `source/pronunciation/`, outside the Pages site.

Build the pack in the app repository with `node scripts/tts/international-pack.mjs --pack build/international-audio/takes`
and `pnpm split:pack --voice intl --previous ../french-audio/site/audio/audio-intl.latest.json`.
Copy the staged `layout.json` to this
repository's root and the files from `build/audio-pack/intl/web/` into `site/audio/`.
Commit the manifest, index, layout and parts together. `audio-intl.latest.json` identifies
the latest release and its checksums. `audio-intl.bin.parts.json` also supports restoring
the recorded takes. The layout allows existing installations to fetch only appended bytes.

As the pack grows, `--part-hosts <file>` can assign new parts to another Pages site. The file
maps the first part number for each host to its HTTPS audio directory. Publish these parts on
their assigned sites before activating the primary manifest. The primary site verifies all parts
including remotely hosted ones. Previous part URLs keep their published bytes.

Run **Publish International French audio** in Actions. The workflow verifies the index and
audio before publishing. Check the public manifest and files after the run. Audio-only releases
reach compatible app versions without an app deploy.

The previous alphabet song, starter pack, and audition samples live in
[Québec French Audio 2](https://github.com/mortal-dog/quebec-french-audio-2/tree/legacy-app-recordings-2026-12-15/recordings).
The `bundled-audio-2026-12-15` tag remains available for builds of earlier app commits.
