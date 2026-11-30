# Minyang Li Personal Website

https://minyangli.github.io/

A static adaptation of [al-folio v0.16.3](https://github.com/alshedivat/al-folio/tree/v0.16.3).
The theme's core Sass, layout classes, typography, profile layout, and publication styles are retained. The top navigation contains only About and Publications. The home page contains About, Education, Publications, and Research & Internship Experience, in that order.

## Update content

Edit the corresponding `get_*` content functions in `build.py`, then run:

```bash
python3 build.py
```

The generated `index.html` and local assets publish directly from `main` with GitHub Pages. A Jekyll or Node runtime is not required for ordinary content updates.

## Theme source

`assets/scss/al-folio/` contains the unmodified upstream core Sass files and MIT license. `assets/scss/main.scss` selects those theme components. The compiled stylesheet is `assets/css/al-folio.css`; local layout adjustments live in `assets/css/site.css`.

To rebuild the theme after changing Sass, use Dart Sass:

```bash
sass --style=compressed --no-source-map assets/scss/main.scss assets/css/al-folio.css
```

## Credits

- [al-folio](https://github.com/alshedivat/al-folio), MIT licensed; license retained beside the vendored Sass.
- Bootstrap and Material Design for Bootstrap retain their upstream notices in the bundled stylesheets.
- The previous content generator was adapted from [m-niemeyer/m-niemeyer.github.io](https://github.com/m-niemeyer/m-niemeyer.github.io); its original MIT notice remains in `LICENSE.md`.
