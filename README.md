# Beadles-Family-Atlas
An interactive genealogical history of our family.

[Visit the Beadles Family Atlas](https://jackbeadles.github.io/Beadles-Family-Atlas/)

## Maintaining the site

GitHub Pages serves the public, read-only website from the root `index.html`.
The page includes its data and artwork. There is no build step or runtime service.
Follow [AGENTS.md](AGENTS.md) for the research, privacy and review requirements.

1. Start with a clean branch from the latest `origin/main`. Review incoming changes before editing. Keep personal exports and backups outside the checkout.
2. Make focused edits to the repository version. Keep person IDs stable and preserve source codes, evidence levels, source images and family connections. The JSON in the `payload` script holds the family data. The page script also contains journey steps, search aliases and timeline entries.
3. Run `python3 tests/check_atlas.py` and `git diff --check`. The offline check uses the Python standard library. It checks internal references and embedded JPEG data. Factual accuracy, external sources, privacy and visual layout still require review.
4. Serve the checkout with `python3 -m http.server 8000 --bind 127.0.0.1`. To check the project subpath, copy only public site files to a temporary directory under `Beadles-Family-Atlas/` and serve its parent. Open `http://127.0.0.1:8000/Beadles-Family-Atlas/`. Check desktop and phone layouts, navigation, ancestry filters, profile citations, search, timeline, map playback and the record viewer.
5. Fetch again, reconcile changes, retest and submit a descriptive pull request into `main`. For owner-requested updates, follow the standing publishing instructions in [AGENTS.md](AGENTS.md). Merge the tested revision, then verify the [live page](https://jackbeadles.github.io/Beadles-Family-Atlas/) matches it. The public address stays the same across updates.
