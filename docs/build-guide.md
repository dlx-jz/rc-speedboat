# RC centre-console speedboat, rev A

Original 3D-printable hull in the style of the boat in the Tremendous Marine RC video, sized for a 220 mm printer. It is made to take a single 3660-size outboard. **Concept: checked on the computer, not yet sliced, printed or floated.**

## Size and float estimates

| | Rev A |
|---|---|
| Hull length / width | 740 / 209 mm (about 885 mm with the outboard) |
| Bottom angle at the stern | about 19 degrees |
| Weight ready to run | about 3.2 kg, assuming a 0.69 kg outboard and a 0.5 kg battery |
| Balance point | 215 mm from the stern (29% of hull length) |
| Water level at rest | 65 mm above the keel at the stern; cockpit floor is at 67 mm |
| Sealed space below the floor | about 5.4 litres, more than the boat weighs, so it should float when swamped if the hatch and joints stay sealed |

The floor sits only about 2 mm above the water at the stern when stopped, so expect small waves to wet it through the drains. They drain once it is moving. Keep weight forward and weigh your real outboard: a heavier one will sink the stern.

## Print settings (Flashforge Adventurer 5M, 0.4 mm nozzle)

| Parts | Filament | Estimate | Settings |
|---|---|---|---|
| Hull, console, seats, lid, servo cover | Haze grey PETG | 1.45 kg | 4 walls, 15% infill, 0.2 mm layers |
| Rings, battery cradle, outboard plate, stand | Copper PETG | 0.2 kg | 4 walls, 40% infill |

- Files are already turned the right way up. Hull 1 stands on its stern; the others stand on their rear face.
- The widest part is 209 mm on a 220 mm bed, so keep the brim at 4 mm or less.
- Bridges to watch in the preview: front of the cockpit in hull 4 (about 22 mm wide), hatch front, servo pad.
- Print `outboard_plate` with 100% infill if you plan to run it hard.

## The outboard

This hull does **not** include an outboard. The dark one in the pictures is a simple stand-in.

- **As in the video:** Tremendous Marine RC Yammy 250 V3 files, $39.99 when checked. 242 mm tall, 3660 brushless motor, 44 mm propeller, 4 mm shaft. Motor, metal lower unit, shaft and propeller are extra. The files are for personal use only, so printed copies cannot be sold.
- **Free to look at first:** a 540-motor outboard on MakerWorld. I could not open that page, so its licence, size and fit are unconfirmed.

**Mounting:** the maker does not publish the bracket's hole pattern. `outboard_plate` is solid in the middle for that reason. Hold your bracket against it, mark and drill. Its slots then allow 14 mm of height adjustment. Start with the outboard's flat anti-splash plate level with the bottom of the hull.

## Other parts to buy

| Qty | Part | Needs to match |
|---|---|---|
| 1 | Water-cooled speed controller for the chosen motor | up to 48 x 38 x 30 mm to fit inside the console |
| 1 | 4S LiPo battery | up to 139 x 47 x 39 mm |
| 1 | Standard-size waterproof servo | screw holes about 49.5 x 10 mm apart |
| 1 | Radio and receiver | receiver up to 30 x 18 x 12 mm, or place it elsewhere under the lid |
| 1 | Cooling pump or water pickup, with hose | not modelled |
| 4 | M4 x 25 bolts, washers and nuts | outboard plate |
| - | 2 mm pushrod and ball links, epoxy, light glass cloth, foam tape | |

## Assembly order

1. Bolt the plate on and epoxy the four nuts inside hull 1 **before** joining it to hull 2. They sit under the floor and cannot be reached later. Seal the bolts, as they are below the waterline.
2. Dry-fit the hull with the three rings, then glue one joint at a time on a flat surface.
3. Glue in the battery cradle through the hatch.
4. Coat the outside with epoxy and light glass cloth, especially the joints and stern. The walls are thin to save weight.
5. Drop in the servo. Run motor wires and the cooling hose through the slot beside it, then seal the slot.
6. Glue the console and seat to the hatch lid. Use foam tape under the lid and tape it down for running.

## First tests

1. Leak-test in a bath for 30 minutes with no electronics.
2. Fit everything and check the floor sits above the water at the stern. Slide the battery forward if not.
3. Run the motor on the stand with hands clear of the propeller, and set the radio to stop if signal is lost.
4. Start at half throttle in calm water. If the bow bounces, move weight forward.

## Checks done

- No collisions between the printed parts and the modelled hardware.
- Every print file is a sealed solid and fits the bed.
- Rolls back upright from 10 to 60 degrees in the float test, assuming the hatch stays sealed. The gunwale reaches the water at about 30 degrees.
- Not checked: strength, slicing, leaks, speed, run time, handling, and fit with a real outboard.

## Sources (checked 29 December 2026)

- Reference video: https://www.youtube.com/shorts/nK_s9z9nXkc
- Outboard sizes and licence: https://tremendousmarinerc.com/products/tmrc-yammy-250-v3-outboard-stl-pack
- Outboard build guide: https://cdn.shopify.com/s/files/1/0597/1374/9077/files/TMRC-V3-Outboard-Build-Guide.pdf
- Balance point, 25 to 35% from the stern (search summary only): https://myplace.frontier.com/~sv_design/Pro%20Boat%20Stealthwakes%20Upgrades%20Info%20SVC_Feb-2022.pdf
- Free outboard (search summary only): https://makerworld.com/en/models/197539-outboard-motor-for-rc
