# mattk311.github.io

GitHub user site for [mattk311.github.io](https://mattk311.github.io/).

This repository publishes the Street Brawler & Ring Brawl hub: original guides, a developer log, publisher pages, and the Play links for the games. The games themselves live in the [street-brawler](https://github.com/mattk311/street-brawler) project and are served at:

- https://mattk311.github.io/street-brawler/
- https://mattk311.github.io/street-brawler/wrestling/

The site is static HTML and CSS. GitHub Pages can deploy it from `main` with no build step.

## Files that must stay intact

- `.well-known/assetlinks.json` — Android Digital Asset Links for Street Brawler (`io.github.mattk311.streetbrawler`)
- `ads.txt` — AdSense authorized seller line for `pub-2660467078967874`
- `app-ads.txt` — AdMob authorized seller line for the Android app

After the first Play Store upload, add the Play App Signing certificate SHA-256 to `.well-known/assetlinks.json` (keep the existing upload-key fingerprint) and push to `main`.

## Local preview

```bash
python3 -m http.server 8080
```

Then open http://127.0.0.1:8080/.
