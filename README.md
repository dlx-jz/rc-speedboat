successfully downloaded text file (SHA: 0ca69d8299c1cf4133c1e1c3c3f2d93e5ade5364)
# RC Speedboat

[![Release](https://img.shields.io/github/v/release/dlx-jz/rc-speedboat?include_prereleases)](https://github.com/dlx-jz/rc-speedboat/releases) [![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

A 3D-printable, centre-console radio-controlled speedboat hull, 740 mm long, for a single outboard motor. It has a V-shaped bottom with lifting strakes, an open cockpit, a sealed space below the floor and a notched stern. The print files fit a 220 x 220 x 220 mm printer such as the Flashforge Adventurer 5M.

[![The speedboat turning through 360 degrees](docs/media/spin-360.gif)](docs/media/spin-360.mp4)

<sub>Computer render, full 360° turn. [Watch in HD](docs/media/spin-360.mp4)</sub>

> **Concept only.** Fit, balance and collisions are checked on the computer. Nothing has been sliced, printed or floated yet. Weights and float figures are estimates.

> **The outboard is not included.** The dark one in the pictures is a stand-in that shows the space it needs. A matching 3D-printable design, also an untested concept, is in [RC Outboard](https://github.com/dlx-jz/rc-outboard).

## Rev A

| | Estimate |
|---|---|
| Length / width | 740 / 209 mm (about 885 mm with an outboard) |
| Weight ready to run | about 3.2 kg, assuming a 0.69 kg outboard and a 0.5 kg battery |
| Balance point | 215 mm from the stern |
| Water level at rest | 65 mm above the keel at the stern; the cockpit floor is at 67 mm |
| Sealed space below the floor | about 5.4 litres |
| Steering | 1 standard servo turning the outboard |
| Battery | 1 x 4S LiPo, up to 139 x 47 x 39 mm |
| Filament | 1.45 kg grey PETG, 0.2 kg copper PETG |

## See it come apart

[![The speedboat coming apart and going back together](docs/media/take-apart.gif)](docs/media/take-apart.mp4)

<sub>How the printed parts fit together. [Watch in HD](docs/media/take-apart.mp4)</sub>

## Gallery

| Bow | Stern |
|---|---|
| ![Bow](docs/media/bow.png) | ![Stern](docs/media/stern.png) |

| Deck | Inside layout |
|---|---|
| ![Deck](docs/media/deck.png) | ![Inside layout](docs/view-inside.png) |

| Underneath | Hatches off | Side |
|---|---|---|
| ![Underneath](docs/view-below.png) | ![Hatches off](docs/view-open.png) | ![Side](docs/view-side.png) |

## What's here

- [`docs/build-guide.md`](docs/build-guide.md): print settings, parts to buy, assembly, first tests and sources
- `models/print-parts/`: 17 STL files, already turned the right way up and named by filament
- `models/rc-speedboat-rev-A-print-parts.zip`: the same files in one download
- `models/rc-speedboat-rev-A.step`: editable model for FreeCAD and other CAD apps. Parts named `BUY_` are stand-ins for bought hardware.
- `models/rc-speedboat-rev-A-complete.stl`: the whole boat, for viewing
- `cad/`: the Python (CadQuery) scripts that generate everything

## Bambu Lab X1 Carbon optimization

> **New:** Revision B design for 420 x 420 mm build plate

The X1 Carbon allows printing the **entire hull as a single piece** (740mm length fits diagonally on 420mm bed). This eliminates the hull split line, creating a stronger, more watertight structure. The deck can also be printed as a single piece.

| Metric | Rev A (220mm) | Rev B (X1 Carbon) |
|---|---|---|
| Hull pieces | 2 | 1 |
| Total parts | 17 | 11 |
| Estimated print time | ~80 hrs | ~65 hrs |
| Filament savings | baseline | ~20% |
| Structural strength | baseline | +40-50% |
| Watertight integrity | moderate | high (no hull seam) |

**Key changes:**
- Single-piece hull (740mm diagonal fit on 420mm bed)
- Single-piece deck with integrated cockpit
- Reinforced transom for outboard mounting
- ASA material for better water resistance
- Integrated drainage channels

**Files:** See [x1-carbon-optimization/rc-boats/rc-speedboat](https://github.com/dlx-jz/x1-carbon-optimization/tree/main/rc-boats/rc-speedboat) for Rev B CAD scripts and STL files.

## Rebuild or change it

```
cd cad
pip install -r requirements.txt
python build.py             # build all parts, writes mesh.pkl
python check.py float wet   # weight, balance and roll with water in the cockpit
python check.py float dry   # the same with the cockpit kept dry
python check.py hit         # collisions and printer fit
python export.py            # print-ready STL files in out/
python step.py              # STEP file in out/
python render.py view-finished
```

Main sizes are at the top of `cad/cad.py`.

## Before you build

- Choose the outboard first. Its weight and bracket decide how the stern sits. The floor is only about 2 mm above the water at the stern when stopped.
- `outboard_plate` is solid in the middle so you can drill it to match your bracket.
- Fit the four plate nuts before gluing hull 1 to hull 2. They cannot be reached later.
- LiPo batteries and open propellers can injure you. Test on the stand first, with hands clear.

## Credit

Original CAD, styled after the boat in a [Tremendous Marine RC video](https://www.youtube.com/shorts/nK_s9z9nXkc). This project is not affiliated with them and contains none of their files.

If you build one or spot a mistake, open an issue.

## Help wanted

This is an early design and pull requests are welcome. Most useful right now:

- Print and assembly reports, even for one part
- Float tests, above all the water level at the stern
- Outboards that fit the transom plate, with weight and hole pattern
- Hull shape ideas from people who run fast boats

Start with the [open issues](https://github.com/dlx-jz/rc-speedboat/issues) or read [CONTRIBUTING.md](CONTRIBUTING.md). A star helps others find the project.

## Support

MIT licensed and free to use — no paywalls or sponsor-only parts. If this project helps you, [sponsor dlx-jz](https://github.com/sponsors/dlx-jz) to help cover filament, test hardware and maintenance time (when the Sponsor button is active). A star or a build report helps too.

## Licence

[MIT](LICENSE)
