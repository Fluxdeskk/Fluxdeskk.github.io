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

This reads the newest release from GitHub, so the Download page links straight to its files.

## License

[AGPL 3.0](LICENSE), like FluxDesk. The [name and logo](https://github.com/Fluxdeskk/FluxDesk/blob/main/TRADEMARKS.md) are reserved. The font is [Instrument Sans](assets/instrument-sans-license.txt), under the SIL Open Font License.
