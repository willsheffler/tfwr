from util import *

def leader_test_noitem(filename, item, speedup=1, iters=1):
    items = lots_of_items()
    items[item] = 100000
    leader_test(filename, speedup, iters, items)

def leader_test(
    filename,
    speedup=-1,
    iters=1,
    items=lots_of_items(),
    softmaxtime=60,
):
    clear()
    unlocks = Unlocks
    globals = {}
    seed = -1
    t = get_time()
    times = []
    for i in range(iters):
        times.append(simulate(filename, unlocks, items, globals, seed, speedup))
    print('runtime:', mean(times))
