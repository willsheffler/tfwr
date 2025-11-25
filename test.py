from util import *

def doit(speedup=-1, filename='maze'):
    clear()
    unlocks = Unlocks
    items = {Items.Weird_Substance: 1000000000, Items.Power: 1000000000}
    globals = {}
    seed = -1
    t = get_time()
    times = []
    for i in range(100):
        times.append(simulate(filename, unlocks, items, globals, seed, speedup))
    print(mean(times))

doit(-1)
