"""Builds src/img/sprites.svg from the pixel grids below.

Each sprite is drawn as text: one character = one pixel, '.' = transparent.
Run: python tools/sprites.py
All sprites are original pixel art made for this site.
"""
from pathlib import Path

PALETTE = {
    "K": "#1d1b16",  # ink outline
    "D": "#5b564c",  # dark grey
    "G": "#a39d8f",  # grey
    "W": "#fffdf7",  # paper white
    "C": "#e0532f",  # coral
    "L": "#c9ec4b",  # lime
    "B": "#3d6fb8",  # screen blue
    "O": "#c9803a",  # bronze
    "Y": "#e7b43c",  # gold
    "M": "#7d93ad",  # mountain
    "N": "#eef3f7",  # snow
}

SPRITES = {
    # Information Systems / projects: laptop with code on screen
    "laptop": """
................
..KKKKKKKKKKKK..
..KBBBBBBBBBBK..
..KBLLLBBBBBBK..
..KBBBBLLLLBBK..
..KBLLBBBBBBBK..
..KBBBBLLLBBBK..
..KBBBBBBBBBBK..
..KKKKKKKKKKKK..
.KGGGGGGGGGGGGK.
KGGGGGDDDDGGGGGK
KKKKKKKKKKKKKKKK
""",
    # Education: graduation cap with tassel
    "cap": """
.......KK.......
.....KKKKKK.....
...KKKKKKKKKK...
.KKKKKKKKKKKKKK.
...KKKKKKKKKK.C.
....KDDDDDDK..C.
....KDDDDDDK..C.
....KKKKKKKK.CCC
.............CCC
""",
    # Subjects: open book
    "book": """
................
.KKKKKK..KKKKKK.
KWWWWWWKKWWWWWWK
KWGGGGWKKWGGGGWK
KWWWWWWKKWWWWWWK
KWGGGGWKKWGGGWWK
KWWWWWWKKWWWWWWK
KWGGGWWKKWGGGGWK
KWWWWWWKKWWWWWWK
KKKKKKKKKKKKKKKK
.......KK.......
""",
    # Achievements: bronze cup (3rd place)
    "trophy": """
..KKKKKKKKKK..
KKKOOOOOOOOKKK
KOKOWOOOOOOKOK
KOKOWOOOOOOKOK
.KKOOOOOOOOKK.
...KOOOOOOK...
....KOOOOK....
.....KOOK.....
......KK......
.....KOOK.....
....KKKKKK....
...KDDDDDDK...
...KKKKKKKK...
""",
    # Hobby: gym
    "dumbbell": """
.KK..........KK.
KCCK........KCCK
KCCKKKKKKKKKKCCK
KCCKGGGGGGGGKCCK
KCCKKKKKKKKKKCCK
KCCK........KCCK
.KK..........KK.
""",
    # Hobby: skiing in the mountains near Almaty
    "mountain": """
.......K........
......KNK.......
.....KNNNK......
....KNNKNNK.....
...KMNK.KNMK..K.
..KMMMKKMMMMKKNK
.KMMMMMMMMMMMMMK
KMMMMMMMMMMMMMMK
KKKKKKKKKKKKKKKK
""",
    # Hobby: Counter-Strike 2 crosshair
    "crosshair": """
.....KKK.....
.....KLK.....
.....KLK.....
.....KKK.....
.............
KKKK.KKK.KKKK
KLLK.KCK.KLLK
KKKK.KKK.KKKK
.............
.....KKK.....
.....KLK.....
.....KLK.....
.....KKK.....
""",    # Plans: flag on a pole
    "flag": """
..KKKKKKKK....
..KCCCCCCCK...
..KCCCCCCCCK..
..KCCCCCCCK...
..KKKKKKKK....
..K...........
..K...........
..K...........
..K...........
.KKK..........
KKKKK.........
""",
    # Contact: paper plane
    "plane": """
............KK
..........KKWK
........KKWWWK
......KKWWWWK.
....KKWWWWWWK.
..KKWWWWWWWK..
KKWWWWWWGWWK..
..KKKWWWGWK...
.....KWWGWK...
.....KWGKK....
......KK......
""",
    # Privacy: padlock
    "lock": """
...KKKKKK...
..KK....KK..
..K......K..
..K......K..
KKKKKKKKKKKK
KYYYYYYYYYYK
KYYYYKKYYYYK
KYYYYKKYYYYK
KYYYYYKYYYYK
KYYYYYYYYYYK
KKKKKKKKKKKK
""",
    # Arrow for external links
    "arrow": """
..KKKKK
....KKK
...KKKK
..KKK.K
.KKK...
KKK....
.K.....
""",
}


def to_symbol(name: str, grid: str) -> str:
    rows = [r for r in grid.strip("\n").split("\n")]
    width = max(len(r) for r in rows)
    assert all(len(r) == width for r in rows), f"{name}: rows have different lengths"
    rects = []
    for y, row in enumerate(rows):
        x = 0
        while x < width:
            ch = row[x]
            if ch == ".":
                x += 1
                continue
            run = 1
            while x + run < width and row[x + run] == ch:
                run += 1
            rects.append(f'<rect x="{x}" y="{y}" width="{run}" height="1" fill="{PALETTE[ch]}"/>')
            x += run
    return f'<symbol id="{name}" viewBox="0 0 {width} {len(rows)}">{"".join(rects)}</symbol>'


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "src" / "img" / "sprites.svg"
    body = "\n".join(to_symbol(n, g) for n, g in SPRITES.items())
    out.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges">\n'
        f"{body}\n</svg>\n",
        encoding="utf-8",
    )
    print(f"wrote {out} ({out.stat().st_size} bytes, {len(SPRITES)} sprites)")


if __name__ == "__main__":
    main()
