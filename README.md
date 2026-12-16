# International French audio

The [French learning app](https://french.doctornova.net) downloads its International French
lesson and flashcard recordings from this repository's GitHub Pages site. In the app, open
**Settings → Pronunciation audio → Download**.

`site/audio/audio-intl.bin.parts.json` lists the ordered pieces of the current Opus pack and
its SHA-256 checksum. `layout.json` records the boundaries of the clips so the next batch
can append to the pack and existing installations can download just the new audio. The app
repository contains the indexes and the build scripts.

After committing a verified pack, run **Publish International French audio** in Actions.
Verify the public manifest and its parts before deploying the matching app build.

The previous alphabet song, starter pack, and audition samples now live in
[Québec French Audio 2](https://github.com/mortal-dog/quebec-french-audio-2/tree/legacy-app-recordings-2026-12-15/recordings).
The `bundled-audio-2026-12-15` tag remains available for builds of earlier app commits.
