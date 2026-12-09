"""Report replicate-level uncertainty and paired-kernel effective exponents."""
import csv
from collections import defaultdict
from math import log, sqrt
from pathlib import Path
from statistics import mean, stdev

folder = Path(__file__).resolve().parents[1] / 'data'
by_size = defaultdict(lambda: defaultdict(list))
for path in sorted(folder.glob('torus_d*_L*.tsv')):
    for row in csv.DictReader(path.open(), delimiter='\t'):
        d, side, r = (int(row[k]) for k in ('d','side','radius'))
        p = (int(row['free_red']) + int(row['free_blue'])) / (2 * side**d)
        by_size[d, side][r].append(p)

print('d\tside\tr\treplicates\tp\tMC_SE\tr^(d/2)*p\tlocal_exponent\texponent_MC_SE')
for (d, side), table in sorted(by_size.items()):
    for r, y in sorted(table.items()):
        n = len(y)
        ybar = mean(y)
        slope, slope_se = 'NA', 'NA'
        if r//2 in table:
            x = table[r//2]
            assert len(x) == n
            xbar = mean(x)
            slope = f'{log(xbar/ybar, 2):.5f}'
            # Delta method for log ratio of two correlated replicate means.
            slope_se = f'{stdev(a/xbar-b/ybar for a,b in zip(x,y))/(sqrt(n)*log(2)):.5f}'
        print(d, side, r, n, f'{ybar:.7f}', f'{stdev(y)/sqrt(n):.7f}',
              f'{r**(d/2)*ybar:.5f}', slope, slope_se, sep='\t')
