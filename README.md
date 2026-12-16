# International French audio

The [French learning app](https://french.doctornova.net) downloads International French
lesson and flashcard recordings from this repository's GitHub Pages site. Open
**Settings → Pronunciation audio** to download the latest compatible release.

Build the pack in the app repository with `node scripts/tts/international-pack.mjs --pack build/international-audio/takes`
and `pnpm split:pack --voice intl --part-mb 45`. Copy the staged `layout.json` to this
repository's root and the files from `build/audio-pack/intl/web/` into `site/audio/`.
Commit the manifest, index, layout and parts together. `audio-intl.latest.json` identifies
the latest release and its checksums. `audio-intl.bin.parts.json` also supports restoring
the recorded takes. The layout allows existing installations to fetch only appended bytes.

Run **Publish International French audio** in Actions. The workflow verifies the index and
audio before publishing. Check the public manifest and files after the run. Audio-only releases
reach compatible app versions without an app deploy.

The previous alphabet song, starter pack, and audition samples live in
[Québec French Audio 2](https://github.com/mortal-dog/quebec-french-audio-2/tree/legacy-app-recordings-2026-12-15/recordings).
The `bundled-audio-2026-12-15` tag remains available for builds of earlier app commits.
