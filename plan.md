---
title: Big Loader v2 plan
---

# DUPLO Big Loader: master plan v2 (printed parts)

[Home](./) · [Sim v2](sim-v2.html) · [Printed parts](parts.html) · [Sim v1](sim-v1.html)

## The idea

v2 runs with no hands. The loco pulls one wagon round an over-and-under figure 8, and bricks cycle from the station chute up to the bridge top and back down, lap after lap. It keeps v1's track, bridge and station. Five 3D-printed parts (teal in the sim) do the two pushes a person made each lap in v1.

- **Station:** a blue action brick pauses the train with the wagon under the chute. A printed lug on the wagon pushes a printed hook on the chute, so the chute tips and pours into the skip.
- **Bridge top:** a green action brick slows the train. An arm on the printed skip climbs a printed ramp beside the track, the skip tips, and the bricks slide down a printed funnel back into the chute.
- **Reset:** gravity. The chute and the skip fall back flat once the lug and the arm have passed.

One lap takes about 36 s at the loco's normal speed. [Watch it run in the sim](sim-v2.html).

## What happens each lap

| Where | Action brick | What the loco does | What happens automatically |
| --- | --- | --- | --- |
| Station, under the bridge | Blue drop | Stops about 2.4 s with a wiggle, then drives on | The lug presses the hook and the chute tips about 15–18°. The wiggle rocks it and bricks pour into the skip. Driving off, the hook rides over the lug (about 21°), drops off the back and the chute falls flat. |
| Right loop | Purple star | Plays a sound, keeps going | Nothing; it marks each lap. |
| Bridge top | Green lightning | Slows to about half speed for about 3.5 s | The skip's arm climbs the ramp, the skip tips about 50° and the bricks slide down the funnel into the chute. Past the ramp's end the skip drops back flat. |
| Down and under the bridge | None | Runs at normal speed | Nothing; the train comes round to the blue brick again. |

The brick behaviours come from the [MakerWorld action-brick notes](https://makerworld.com/en/models/2192883-duplo-compatible-action-bricks). The pause and slow times are estimates: measure them on your loco before fixing the brick positions.

## Layout

The track is v1's figure 8, unchanged. Lay it in this order, starting at the bridge's west foot and heading east (the train runs the other way):

1. **Bridge:** ramp 5086, middle 5087, middle 5087, ramp 5086, built as the 10426 instructions show.
2. **Right loop, turning right:** 5 curves, 1 straight, 1 curve, 1 straight, 3 curves.
3. **Under-run, heading back toward the bridge:** straight 6377, the station straight 5370, straight 6377 (this one passes under the bridge), straight 6377.
4. **Left loop, turning left:** curve, straight, curve, straight, 2 curves, straight, 5 curves. This brings you back to the bridge's west foot.

That is 18 curves and 9 straights. The printed ramp and funnel sit on the bridge deck's edges and the hook hangs from the chute, so the loco never runs over a printed part.

## The station: the chute pours itself

The station is v1's: the 5370 straight under the bridge, a stack of five 2×4 bricks (3011) on each side plate at the bridge end, the 4777 crossbar across the stacks, and the 4775 chute in the crossbar's cradle with its trough toward the bridge.

- **Blue drop brick** on the plain straight just past the station, about 5 cm beyond the station straight's far end. Move it a stud at a time until the loco stops with the skip under the trough's lip.
- **Printed hook** strapped under the chute on the train's left as it leaves the bridge. Its foot sits about 42 mm left of the track centre, 37 mm above the rail tops and 22 mm past the chute's pivot.
- **Printed lug** on a printed 4×4 plate on the wagon's front spot: a post about 25 mm long and 7 mm thick just outside the wagon's left edge, its top about 50 mm above the rail tops.

How it pours: the loco stops on the blue brick with the lug already pressing the hook's foot, so the chute leans about 15–18°. The loco's wiggle shakes the last bricks out. Driving on, the foot rides over the lug (the chute peaks at about 21°), drops off the back, and the chute falls flat.

## The bridge top: the skip tips itself

- **Green lightning brick** on the flat top, about 45 mm past the point above the under-run. The train crawls for about 3.5 s, long enough to cover the whole ramp.
- **Printed skip** on the wagon's rear spot. **It reuses the real DUPLO hinge:** the skip carries the same hinge half as the set's tipper box (a barrel with two domed pins), so it snaps into one of the set's own red hinge plates (65084) in place of a tipper box. The hinge sits at the wagon's left edge, about 34 mm above the rail tops. The skip is about 64 mm square, with a low lip on the hinge side and a tall back wall.
- **Arm and pad** off the skip's back wall. The pad hangs just above rail-top height, about 42 mm right of the track centre.
- **Printed ramp** on the deck's right shoulder under the pad's path. It rises about 67 mm, stays level, then drops sheer. About 150 mm long.
- **Printed funnel** clamped on the deck's left edge, about 100 mm wide with side walls. It catches bricks off the skip's lip and drops them into the trough.

How it tips: the pad meets the ramp and climbs; the skip tips toward the chute side, up to about 50°, and the bricks slide out from about 30°. At the sheer drop the pad falls off and the skip swings back flat on its own weight.

Why not keep the real tipper box? Its hinge-side wall is as tall as the far wall (about 36 mm), so it only empties past about 110°. The printed skip keeps the real hinge but has a low lip, so it pours at 50°.

## Printed parts

STLs and the generator are on the [printed parts page](parts.html). All sizes come from one Python script, `cad/parts.py`; change a number and rebuild.

Every STL is already turned the way it should print, and none needs supports: each was sliced at 0.2 mm layers and checked for floating islands and for anything leaning out more than 45°. The only flat ceilings left are short bridges, about 6 mm at most, inside the hollow undersides of the two plates: above the height the wagon's studs reach, the inside walls and tubes slope in at 45°. Turn supports off for the plates; supports in there would stick inside the tubes and spoil the grip.

| Part | Where it goes | Notes |
| --- | --- | --- |
| `skip_tray.stl` | The skip's box | Floor down. A rail on the front drops into the hinge piece; a rail on the back takes the arm. |
| `skip_hinge.stl` | Snaps into the 65084 hinge plate on the wagon's rear spot | Two hinge pieces, pins 2.2 mm (1 notch) and 2.4 mm (2 notches). Print this first: keep the one that clicks in and swings freely, and that one is the skip's hinge. |
| `skip_arm.stl` | Slides up onto the tray's back rail | Prints upside down. Its pad rides the ramp. |
| `lug_plate.stl` | Wagon's front spot (4×4 plate) | Studs up, no supports. |
| `chute_hook.stl` | Under the chute's left side, strapped with 2 zip ties | Lies on its side. Measure the chute's wall with the gauge first. |
| `ramp.stl` | Bridge deck, right shoulder | Zip-tie or tape it down. |
| `funnel.stl` | Bridge deck, left edge (clamps over it) | Stands on one side wall, about 100 mm tall: use a brim. Set `DECK_T` from the gauge first. |
| `test_stud_fit.stl` | Print first | Three 2×2 plates with 1, 2 and 3 notches (fit 0.0 / 0.1 / 0.2 mm). Keep the one that grips like real DUPLO and set `FIT`. |
| `test_gauge.stl` | Print first | Slots 10–16 mm and 3–6 mm: read the bridge deck edge and the chute wall. |

**Putting the skip together.** Snap the hinge piece into the hinge plate on the wagon. Lower the tray straight down so its front rail drops into the hinge piece's slot. Slide the arm up onto the rail on the tray's back wall until it stops. Try it on the ramp dry first; then put a drop of superglue in each slot. The joints take the load without glue (the tray's weight seats it in the hinge, and the ramp pushes the arm onto its rail), but glue stops the arm sliding off when the skip drops back.

PLA or PETG is fine. Don't print in an action-brick colour (blue, green, purple, orange, yellow, red, dark red): the loco reads colours.

## LEGO parts

The same parts as v1. Of the tipper-box kit, **one red hinge plate (65084) stays on the wagon** and carries the printed skip; the two tipper boxes and the other hinge plate stay in the box. If the skip won't swing back flat, swap the hinge plate for **13355**, the same plate without the red friction gaskets.

| Part | Number | Qty | From |
| --- | --- | --- | --- |
| Bridge ramp | 5086 | 2 | 10426 |
| Bridge middle section | 5087 | 2 | 10426 |
| Straight track | 6377 | 8 | 10426 |
| Straight track with 2×8 side plates | 5370 | 1 | 10426 or 10428 |
| Curved track | 6378 | 18 | 15 from 10428, 3 to buy |
| Push & Go loco | 103651c01 | 1 | 10428 |
| Train base 4×8 (the wagon) | 28759c01 | 1 | 10428 |
| Hinge plate 2×2 (red gaskets) | 65084 | 1 | 10428 (or 13355) |
| Crossbar with lever | 4777 | 1 | 10428 |
| Chute | 4775 | 1 | 10428 |
| Action brick, drop (blue) | 35962pb11 | 1 | 10428 |
| Action brick, lightning (green) | 35962pb14 | 1 | 10428 |
| Action brick, star (purple) | 35962pb08 | 1 | 10428 |
| Brick 2×4 | 3011 | 10 | any DUPLO bricks |
| Brick 2×2, the cargo | 3437 | 3 | any DUPLO bricks |

**To buy:** the 10426 Train Bridge and Tracks set, and 3 curved track pieces (6378).

## Build and test order

1. Lay the figure 8 and the bridge. Run the loco and the empty wagon with no action bricks.
2. Build the station; leave about a centimetre between the trough floor and the loco's top.
3. Print the three test pieces. Set `FIT`, the hinge pin size, `DECK_T` and `CHUTE_WALL_T` in `parts.py`, rebuild, then print the five parts.
4. Fit the lug plate and the hook. Push the wagon slowly through the station by hand: the chute should lean, peak at about 21°, then drop back flat.
5. Place the blue brick and tune it a stud at a time.
6. Snap the skip into the hinge plate. Lift it and let go: it should swing back flat.
7. Place the ramp and the funnel. Push the wagon over the bridge top by hand: the skip should tip to about 50° and drop back after the sheer end.
8. Place the green brick. Run powered with 1 cargo brick, then 2, then 3.
9. Let it run for 10 minutes with someone watching.

## Risks and fallbacks

| Risk | Fallback |
| --- | --- |
| Loco brushes the hook (about 4 mm to spare) | Move the hook's bar and the lug 3 mm further out (`HOOK_REACH`, `LUG_Z0/1`). |
| Hook jams on the lug | Round the foot and the lug's top more. |
| Not every brick pours at the station | Make the lug 2–3 mm taller (`LUG_TOP`); carry 2 bricks, not 3. |
| Skip still holds bricks at the sheer drop | Lengthen the ramp's level part. |
| Skip doesn't fall back flat | Swap the 65084 hinge plate for 13355 (no gaskets); add a little weight low on the back wall. |
| Skip pins too tight or loose in the hinge plate | Use the hinge test piece and change `PIN_R`. |
| Wagon deck height differs from the estimate | Measure it, set `WAGON_DECK`; the ramp height follows. |
| Loco reads a printed part as an action brick | Don't print in action-brick colours. |
| A child pulls off or breaks a printed part | Thick walls, sanded edges, an adult nearby. Printed parts aren't toy-tested like real DUPLO. |

## Sources

- BrickLink inventories: [10428](https://www.bricklink.com/catalogItemInv.asp?S=10428-1), [10426](https://www.bricklink.com/catalogItemInv.asp?S=10426-1)
- BrickLink parts: [65084 hinge plate](https://www.bricklink.com/v2/catalog/catalogitem.page?P=65084), [13355 hinge plate](https://www.bricklink.com/v2/catalog/catalogitem.page?P=13355), [4775 chute](https://www.bricklink.com/v2/catalog/catalogitem.page?P=4775), [4777 crossbar](https://www.bricklink.com/v2/catalog/catalogitem.page?P=4777), [5086](https://www.bricklink.com/v2/catalog/catalogitem.page?P=5086), [5087](https://www.bricklink.com/v2/catalog/catalogitem.page?P=5087), [5370](https://www.bricklink.com/v2/catalog/catalogitem.page?P=5370)
- [LDraw parts library](https://library.ldraw.org/) (geometry of the hinge plate, tipper box, track and DUPLO studs)
- [BrickArchitect: 65084](https://brickarchitect.com/parts/65084)
- [MakerWorld: DUPLO-compatible action bricks](https://makerworld.com/en/models/2192883-duplo-compatible-action-bricks)
- [onemetre.net: DUPLO track dimensions](https://www.onemetre.net/OtherTopics/Duplo/Track%20dims/DuploTrack.htm)

Fan-made. LEGO and DUPLO are trademarks of the LEGO Group, which does not sponsor or endorse this project.
