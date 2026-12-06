# Changelog

## 1.0.0 — 2026-12-05
First public release.
- Infinite chalkboard (tiled storage, seamless slate texture), zoom 10 %–300 %.
- Finger (multi-touch), pen (pressure, eraser end) and mouse (right button erases).
- Multi-touch toggle: off = one finger draws, pinch to zoom, three fingers pan (with momentum);
  on = every finger draws, three fingers put down together pan.
- Smooth, frame-synced zoom/pan; ~1–6 ms per frame at every zoom level.
- Chalk colours, three sizes, sponge with a faint smudge, undo (80 steps), animated wipe (undoable),
  save picture of the view to ~/Pictures, mini-map, zoom to fit the drawing.
- Board and view saved between sessions; tiles load lazily.
