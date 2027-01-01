# RC Speedboat on a Bambu Lab X2D

> Checked on the computer only. Nothing here has been sliced or printed yet.

The hull prints in **3 pieces instead of 4**. Files: [`models/rc-speedboat-rev-A-print-parts-x2d.zip`](../models/rc-speedboat-rev-A-print-parts-x2d.zip).

| | 220 mm printer | X2D |
|---|---|---|
| Hull pieces | 4 | 3 |
| Print files | 17 | 15 |
| Tallest hull piece | 200 mm | 247 mm |
| Estimated weight | 3.18 kg | 3.18 kg |
| Balance point from the stern | 215 mm | 217 mm |

![Hull sections and deck parts](view-exploded-x2d.png)

## What changed

- Joints sit 247 and 494 mm from the stern, with two joint rings instead of three.
- The wall that seals the bow moved from 580 to 494 mm, so it prints flat on the bed. The sealed bow space grows from about 0.44 to 1.0 litre.
- The first joint crosses the battery hatch opening. Glue that joint on a flat surface and check that the hatch lid still seals.
- The battery cradle has a notch over ring 1. Do not mix hull pieces, rings or cradle between the two sets.

Hull pieces stand on end, so use a brim. The widest is 209 mm. Fit the four outboard plate nuts before gluing hull 1 to hull 2.

Checked: no collisions, every file is a sealed solid and fits, and it still rolls back upright from 10 to 60 degrees, with the cockpit dry or wet.

## Printing on the X2D

- Start from Bambu Studio's own profile for your exact filament. We have not tested any settings, so we list none.
- Use the heated chamber for ASA and ABS. Leave it off for PLA and LW-PLA, and follow the filament maker for PETG.
- The full 256 x 256 x 260 mm is for the main nozzle on its own. With both nozzles the width drops to about 235 mm.

## Build it yourself

```
cd cad
PRINTER=x2d python build.py
PRINTER=x2d python check.py hit
PRINTER=x2d python export.py
```

Without `PRINTER=x2d` you get the standard 220 mm version, unchanged.
