# FluxDesk website

The source of <https://fluxdeskk.github.io/>. Plain HTML and CSS, one small script, no trackers and no build dependencies beyond Python 3.11.

## Change something

Edit the files in `src`, then build. Never edit the pages outside `src`, because the next build replaces them.

```sh
python src/build.py            # write the pages
python src/build.py --serve    # write them and open http://localhost:8000/
```

| To change | Edit |
| --- | --- |
| Words on a page | `src/pages` |
| Header, footer, page settings | `src/layout.html`, `src/site.json` |
| Colors and layout | `src/style.css` |
| The guides | `guides` in the [FluxDesk repository](https://github.com/Fluxdeskk/FluxDesk), checked out beside this one as `fluxdesk` |
| Pictures | `src/images.py` |

Keep `google936b79356f4045f2.html`. It proves to Google Search Console who owns the site, and deleting it ends that access.

The build stops if a link, picture, title or description is broken or missing. It also writes `sitemap.xml`, `robots.txt` and `llms.txt`, and dates a page only when its words change.

## After a FluxDesk release

```sh
python src/build.py --release
```

This reads the newest release from GitHub into `src/release.json`. It stops if a package of `src/packages.json` is missing, which has the same names as `packaging/release-packages.json` in the FluxDesk repository.

The Download page links straight to the files. `src/site.js` picks the package for the visitor's system and processor, and asks where a browser hides the processor of a Mac. It also looks for a newer release than the one the page was built with, so a new release is offered at once. The same goes for a version that is published again with other files, and while there is no release at all, the page says so instead of linking to nothing. Build and publish the site anyway, for visitors without JavaScript and for the guides.

The guides come from the checkout beside this one. To publish those of a release and not of work in progress, build with the environment variable `FLUXDESK` set to a folder with that version.

## License

[AGPL 3.0](LICENSE), like FluxDesk. The [name and logo](https://github.com/Fluxdeskk/FluxDesk/blob/main/TRADEMARKS.md) are reserved. The font is [Instrument Sans](assets/instrument-sans-license.txt), under the SIL Open Font License.
