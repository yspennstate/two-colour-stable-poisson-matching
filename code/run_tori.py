"""Run the reference torus jobs one at a time after compiling torus.cpp."""
import os
from pathlib import Path
import resource
import sys
import time

binary = Path(sys.argv[1]).resolve()
outdir = Path(__file__).resolve().parents[1] / 'data'
jobs = [(2, 128, 64, 2301781, 16), (2, 256, 48, 2301782, 32),
        (3, 32, 64, 2301783, 4), (3, 64, 32, 2301784, 8)]
for dim, side, reps, seed, radius in jobs:
    stem = f'd{dim}_L{side}'
    start = time.monotonic()
    with (outdir / f'torus_{stem}.tsv').open('w') as out:
        pid = os.fork()
        if pid == 0:
            os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
            cap = 850 * 1024**2
            resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
            os.dup2(out.fileno(), 1)
            os.execv(binary, [str(binary), *map(str,(dim,side,reps,seed,radius))])
        _, status, usage = os.wait4(pid, 0)
    if status != 0:
        raise RuntimeError(f'{stem} exited with {os.waitstatus_to_exitcode(status)}')
    (outdir / f'resource_{stem}.txt').write_text(
        f'max_rss_kib={usage.ru_maxrss} elapsed_s={time.monotonic()-start:.2f}\n')
