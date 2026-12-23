"""Estimation distribuée de pi. Dépendances : numpy, dask[distributed]."""
import argparse
import time
import numpy as np

def count(n, seed):
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, (n, 2))
    return int(np.count_nonzero(np.sum(x*x, axis=1) <= 1)), n

def main():
    from dask.distributed import Client
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=1000000)
    p.add_argument("--blocks", type=int, default=16)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--scheduler")
    a = p.parse_args()
    if not 1 <= a.blocks <= a.n or a.workers < 1:
        p.error("require 1 <= blocks <= n and workers >= 1")
    sizes = [a.n//a.blocks + (i < a.n%a.blocks) for i in range(a.blocks)]
    seeds = np.random.SeedSequence(42).spawn(a.blocks)
    start = time.perf_counter()
    with (Client(a.scheduler) if a.scheduler else Client(n_workers=a.workers, threads_per_worker=1)) as client:
        results = client.gather(client.map(count, sizes, seeds))
    k, n = map(sum, zip(*results))
    assert n == a.n and 0 <= k <= n
    print("pi =", 4*k/n, "N =", n, "seconds =", time.perf_counter()-start)

if __name__ == "__main__":
    main()
