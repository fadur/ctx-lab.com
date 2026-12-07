# Tools

Scripts that produce files committed elsewhere in the repo. None of them run during the
Hugo build.

## Share images

`tools/og.html` is the source for the default share image and for the blank card that
article titles are drawn onto at build time (see `layouts/_partials/og-image.html`).

```sh
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless --hide-scrollbars --allow-file-access-from-files \
  --window-size=1200,630 --screenshot=static/og-image.png "file://$PWD/tools/og.html"
"$CHROME" --headless --hide-scrollbars --allow-file-access-from-files \
  --window-size=1200,630 --screenshot=assets/og/base.png "file://$PWD/tools/og.html?base"
```

## Fonts

`tools/build-fonts.py` downloads Newsreader from Google Fonts and writes the trimmed web
fonts and the static cut used for share images. Licences are in `static/fonts/`.

```sh
pip install fonttools brotli
python3 tools/build-fonts.py
```
