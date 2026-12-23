# Stillwater

A quiet dark theme for T3 Code on desktop and web. Warm stars sit above a mountain lake. Fine, irregular flecks pick out light on the ridges and water while the sky stays smooth.

![Stillwater with a starry lake and context and memory meters below the existing thread details](docs/theme-preview.png)

*Screenshot of the theme styles with sample data.* The [design mockup](docs/approved-design.png) shows the appearance options.

Open [tools/preview.html](tools/preview.html) locally to see the glass stylesheet and textured artwork with a static sample conversation. The preview uses no live app data.

## Install

Copy one pair from [themes/](themes/) into the T3 Code environment's themes folder (normally `~/.t3/userdata/themes/`). Keep the two files together and select the theme under **Settings → Appearance** in dark mode.

| Theme | Files | Panels |
| --- | --- | --- |
| Stillwater | [stillwater.json](themes/stillwater.json) and [stillwater.png](themes/stillwater.png) | Translucent sidebar, frosted composer, details and menus |
| Stillwater Solid | [stillwater-solid.json](themes/stillwater-solid.json) and [stillwater-solid.png](themes/stillwater-solid.png) | Opaque surfaces without blur |

Both pairs include the print texture. For a smooth landscape, use a copy of [the original artwork](src/stillwater.png) in place of the installed PNG. Name that copy `stillwater.png` or `stillwater-solid.png` to match the JSON. To restore the texture, copy the corresponding PNG from `themes/` again.

## Context and memory

Right-click the **thread details card** on the right and enable **Context window**. For RAM, also enable **Machine load**, which includes CPU and disk. Leave **Usage limits** and the other items as you prefer.

T3 places Context window and Machine load at the bottom by default. If you have a custom layout, drag those blocks below the existing sections using their handles. T3 saves the order. The theme leaves the tabs, controls, other metrics and keyboard navigation in place.

T3 supplies the readings. Context appears when a thread reports it, and machine data depends on the environment. The theme colours the existing bars and adds quarter marks below the context bar. If T3 changes its internal bar markup, those details may revert to the app's styling.

## Build

Use Python 3.10 or later. No third-party packages are required.

```sh
python tools/build.py
python tools/build.py --check
```

The first command writes both pairs to `themes/`. The second rebuilds in memory and compares every file byte for byte. Neither command installs anything.

- `src/theme.json` holds the dark palette. `src/base.css` styles the glass preset and `src/solid.css` overrides its surface settings.
- `src/stillwater.png` is the smooth source. Keep it as a non-interlaced, 8-bit RGB PNG.
- `tools/print_art.py` uses a fixed random seed to sample the brighter parts of the lower landscape. `tools/build.py` packages the CSS and checks T3's size limits.
- `docs/` contains the design reference.

[Cloudbreaker by Haaris-7](https://github.com/Haaris-7/Cloudbreaker) inspired the project layout and the idea of styling T3's native meters. Stillwater's artwork was created with ImageGen. Its print texture, styles and build code are original to this project.
