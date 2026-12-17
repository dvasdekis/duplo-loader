# DUPLO Big Loader

A hands-free brick loader for the LEGO DUPLO Big Interactive Community Train (10428) and the Train Bridge and Tracks set (10426).

Site: https://dvasdekis.github.io/duplo-loader/

- `index.html`: landing page
- `sim-v2.html`, `sim-v1.html`: 3D simulations (three.js)
- `plan.md`: the v2 plan (layout, parts, build order, risks)
- `parts.html`: STL viewer and downloads
- `stl/`: printable parts
- `cad/parts.py`: parametric generator for every STL

## Rebuilding the STLs

```
pip install manifold3d numpy
cd cad
python parts.py            # all parts
python parts.py skip_tray ramp  # just some
```

The numbers at the top of `parts.py` are the same ones the v2 sim uses. Print the test pieces first and set:

- `FIT`: stud clearance, from `test_stud_fit` (1, 2, 3 notches = 0.0, 0.1, 0.2 mm)
- `PIN_R`: hinge pin radius. `skip_hinge.stl` holds both sizes (1, 2 notches = 2.2, 2.4 mm); keep the one that fits
- `DECK_T`, `CHUTE_WALL_T`: from `test_gauge`
- `WAGON_DECK`: wagon stud surface above the rail tops (the ramp height follows it)

Every STL is exported the way it should print, with no supports needed. The skip is three pieces (tray, hinge, arm) that slot together with dovetails.

The skip's hinge piece is the same hinge half as the set's tipper box (35960), so it snaps into a real DUPLO hinge plate (65084, or 13355 without the friction gaskets). Hinge and stud sizes were taken from the [LDraw parts library](https://library.ldraw.org/).

Fan-made. LEGO and DUPLO are trademarks of the LEGO Group, which does not sponsor or endorse this project.
