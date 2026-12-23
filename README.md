# Stillwater

A quiet dark theme for T3 Code on desktop and web. Warm stars sit above a mountain lake. Fine, irregular flecks pick out light on the ridges and water while the sky stays smooth.

![Stillwater running in T3 Code, with a TypeScript example and live context and memory meters](docs/app-stillwater.jpg)

*T3 Code desktop with an example conversation and live metrics.* See [Stillwater Solid](docs/app-solid.jpg) for the opaque surfaces.

<details>
<summary>Glass command palette</summary>

![Stillwater's glass command palette in T3 Code desktop](docs/app-glass.png)

</details>

## Install

Copy one pair from [themes/](themes/) into the T3 Code environment's themes folder (normally `~/.t3/userdata/themes/`). Keep the two files together and select the theme under **Settings → Appearance** in dark mode.

| Theme | Files | Panels |
| --- | --- | --- |
| Stillwater | [stillwater.json](themes/stillwater.json) and [stillwater.png](themes/stillwater.png) | Translucent sidebar, frosted composer, details and menus |
| Stillwater Solid | [stillwater-solid.json](themes/stillwater-solid.json) and [stillwater-solid.png](themes/stillwater-solid.png) | Opaque surfaces without blur |

Both pairs include the print texture. For a smooth landscape, use a copy of [the original artwork](src/stillwater.png) in place of the installed PNG. Name that copy `stillwater.png` or `stillwater-solid.png` to match the JSON. To restore the texture, copy the corresponding PNG from `themes/` again.

## Context and memory

Open **Thread details** in the chat header, then right-click inside the card. Under **Show in thread details**, enable **Context window** and **Machine load**. Both are off by default. **Memory** in Machine load shows used RAM / total RAM for the environment running the thread. CPU and disk appear in the same section.

T3 places Context window and Machine load at the bottom by default. If you have a custom layout, drag those blocks below the existing sections using their handles. T3 saves the order. The theme leaves the tabs, controls, other metrics and keyboard navigation in place.

The host must be connected and reporting metrics for Machine load to appear. A remote thread shows the remote host's RAM. Context appears once the model reports token usage. The theme styles the native numbers and adds quarter marks below the context bar.

![Live context and machine load in the T3 Code desktop app](docs/app-metrics.png)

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
- `docs/` contains the app screenshots and earlier design studies. [The static preview](tools/preview.html) lets you check the stylesheet locally with sample data.

[Cloudbreaker by Haaris-7](https://github.com/Haaris-7/Cloudbreaker) inspired the project layout and the idea of styling T3's native meters. Stillwater's artwork was created with ImageGen. Its print texture, styles and build code are original to this project.
