# Math Sergeant

Math Sergeant is an arithmetic drill game for the TI-84 Evo, written in Python. A drill sergeant briefs you, drills you on a unit, and reacts to every answer. Miss a skill and the medic takes you through a remedial round. Progress and spaced review are saved in list **L5**.

![Math Sergeant screens](docs/preview_mathsgt.png)

Six units, from BOOT CAMP through FORCE RECON, cover 24 skills: the four operations, signed arithmetic, order of operations, fractions, percents, proportions, two-step equations, slope, functions, powers, roots, quadratics, exponent rules, logs, trig, sequences, and systems. Ranks run from RECRUIT to LEGEND.

## Calculator files (repo root)

| File | Send to | What it is |
| --- | --- | --- |
| `MATHSGT.py` | **RAM** | The game |
| `SGT.8xv2` | **Archive** | Sergeant portrait (106x102 IM8C image AppVar) |
| `MEDIC.8xv2` | **Archive** | Medic portrait (106x102 IM8C image AppVar) |

## Install

1. Connect the calculator and open [TI Connect Evo](https://connectevo.ti.com).
2. Send `MATHSGT.py` to **RAM**.
3. Send `SGT.8xv2` and `MEDIC.8xv2` to **Archive**. If the portraits are missing, the game still runs and draws a labeled fallback frame.
4. On the calculator, open the Python app, choose `MATHSGT`, and run it.

Keep other unused `.py` scripts out of RAM (move them to Archive). They share the memory MicroPython compiles in, and too many can cause a `MemoryError` at startup.

## Controls

- Title: **Left/Right** pick a unit, **ENTER** deploy, **CLEAR** quit.
- Briefing: **ENTER** starts the drill, **N** returns to the menu.
- Drill: type the answer (digits, `.`, `/`, and `-` for negatives; **DEL** deletes a character) and press **ENTER**. **Left/Right** calls the medic for help. **CLEAR** erases the typed answer, or returns to the menu if the answer is empty. **N** returns to the menu.
- After a correct answer: **ENTER** next, **N** menu.
- Medic: **ENTER** retry, **S** next, **N** menu.

The footer on each screen shows the keys that apply there.

## Save slot

Progress is stored in list **L5**. Don't use L5 for other data while you want to keep Math Sergeant progress.

## Repository layout

- `MATHSGT.py`, `SGT.8xv2`, `MEDIC.8xv2`: calculator-ready files.
- `tests/`: `test_mathsgt.py`, the screen log it writes (`mathsgt_screens.json`), and `mock_sgt/`, desktop stand-ins for `ti_draw`, `ti_image`, and `ti_system`.
- `tools/`: `make_im8c.py` encodes the portraits from `sgt_src.jpg` and `medic_src.jpg` and decodes/verifies `.8xv2` IM8C files (fixture in `tools/spec/`). `render_mathsgt.py` and `zoom_mathsgt.py` rebuild the preview sheets.
- `docs/`: preview images.

## Development

Requires Python 3 and Pillow (for the tools only). Run from the repo root:

```sh
python3 tests/test_mathsgt.py          # 71 checks; also writes tests/mathsgt_screens.json
python3 tools/make_im8c.py             # rebuild SGT.8xv2 and MEDIC.8xv2, writes docs/preview_im8c.png
python3 tools/render_mathsgt.py        # rebuild docs/preview_mathsgt.png (run the tests first)
python3 tools/zoom_mathsgt.py          # rebuild docs/preview_zoom.png
```
