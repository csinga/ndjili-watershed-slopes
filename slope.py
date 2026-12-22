"""Slopes in the N’djili watershed."""

from collections import Counter, defaultdict
from math import isfinite


def cells(data, *names):
    """Yield row, column and aligned values. Null values are preserved."""
    layers = [data[name] for name in names]
    rows = len(layers[0])
    cols = len(layers[0][0]) if rows else 0
    if not cols or any(len(a) != rows or any(len(r) != cols for r in a) for a in layers):
        raise ValueError("Expected nonempty rectangular grids of equal size")
    for r in range(rows):
        for c in range(cols):
            yield r, c, tuple(a[r][c] for a in layers)


def hectares(data):
    size = data["cell_m"]
    if not isfinite(size) or size <= 0:
        raise ValueError("Provide the positive cell width in metres")
    return size ** 2 / 10000


from math import hypot


def analyze(data):
    unit = hectares(data)
    z = data["elevation_m"]
    step = 8*data["cell_m"]
    cutoff = data["threshold_pct"]
    if not isfinite(cutoff) or cutoff<0:
        raise ValueError("Invalid slope threshold")
    values = defaultdict(list)
    raster = [[None]*len(row) for row in z]
    for r,c,(_,region) in cells(data,"elevation_m","zones"):
        if region is None or r in (0,len(z)-1) or c in (0,len(z[0])-1):
            continue
        kernel = [x for row in z[r-1:r+2] for x in row[c-1:c+2]]
        if None in kernel:
            continue
        if not all(map(isfinite,kernel)):
            raise ValueError("Invalid elevation")
        a,b,d,e,center,f,g,h,i = kernel
        dx = (d+2*f+i-a-2*e-g)/step
        dy = (g+2*h+i-a-2*b-d)/step
        pct = 100*hypot(dx,dy)
        raster[r][c] = round(pct,4)
        values[region].append(pct)
    stats = {k:dict(valid_ha=unit*len(v), steep_ha=unit*sum(s>=cutoff for s in v),
                    mean_pct=sum(v)/len(v)) for k,v in values.items()}
    return dict(slope_pct=raster,zones=stats)

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
