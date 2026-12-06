#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Headless smoke test for jinn-blackboard (needs a display; CI runs it under xvfb-run).
Uses a throwaway data directory, never your real board."""
import importlib.machinery, importlib.util, math, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, "..", "jinn-blackboard")


def load():
    loader = importlib.machinery.SourceFileLoader("jinn_blackboard", APP)
    spec = importlib.util.spec_from_loader("jinn_blackboard", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


def alpha_max(tile):
    return max(tile.surf.get_data()[3::4])


def main():
    if "JB_CHILD" not in os.environ:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, XDG_DATA_HOME=tmp, JB_CHILD="draw")
            subprocess.run([sys.executable, __file__], env=env, check=True)
            env["JB_CHILD"] = "reload"                 # fresh process: lazy loading from disk
            subprocess.run([sys.executable, __file__], env=env, check=True)
        print("ALL OK")
        return

    jb = load()
    b = jb.Board()
    if os.environ["JB_CHILD"] == "draw":
        k = ("m", 1)
        b.z, b.ox, b.oy = 1.0, -1500.0, -900.0          # negative board coordinates on purpose
        b.tz, b.tox, b.toy = b.z, b.ox, b.oy
        b.s_begin(k, 100, 300)
        for i in range(1, 160):
            b.s_move(k, 100 + i * 8, 300 + 100 * math.sin(i / 10))
        b.s_end(k)
        st = b.history[-1]
        assert len(st.tiles) >= 3, st.tiles
        assert all(alpha_max(b.tiles[t]) > 200 for t in st.tiles), "chalk missing"
        b.undo()
        assert all(t not in b.tiles or alpha_max(b.tiles[t]) == 0 for t in st.tiles), "undo left chalk"
        b.s_begin(k, 100, 300)
        for i in range(1, 160):
            b.s_move(k, 100 + i * 8, 300 + 100 * math.sin(i / 10))
        b.s_end(k)
        b.s_begin(("m", 3), 600, 100, erase=True); b.s_move(("m", 3), 600, 600); b.s_end(("m", 3))
        w = jb.Stroke("wipe"); b.apply_wipe(w); b.commit(w)
        assert all(alpha_max(t) <= 20 for t in b.tiles.values()), "wipe left chalk"
        b.undo()
        assert any(alpha_max(t) > 200 for t in b.tiles.values()), "undo of wipe failed"
        b.save_state()
        n = len([f for f in os.listdir(jb.TILEDIR) if f.endswith(".png")])
        assert n >= 3, n
        print(f"draw/undo/sponge/wipe/save OK ({n} tiles saved)")
    else:
        assert b.on_disk and not b.tiles, "tiles should load lazily"
        assert abs(b.ox + 1500) < 1 and abs(b.oy + 900) < 1, (b.ox, b.oy)
        import cairo
        out = cairo.ImageSurface(cairo.FORMAT_RGB24, b.W, b.H)
        b.render_view(cairo.Context(out))
        assert b.tiles, "tiles in view were not loaded"
        for z in (3.0, 1.0, 0.3, 0.1):                 # every zoom level renders
            b.z = z
            b.render_view(cairo.Context(out))
        print(f"reload OK ({len(b.tiles)} tiles loaded on demand, view restored)")


if __name__ == "__main__":
    main()
