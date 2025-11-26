from util import *
from cactus import *

N,E,S,W = North,East,South,West
opposite = {N:S,E:W,S:N,W:E,None:None}
directions = [N,E,S,W]
    
def make_gold(N=100000):
    clear()
    start = num_items(Items.Gold)
    # 12.16 without initial move, 13.54 with
    #  without 12.38 initial move, 12.86 with
    # move_to(get_world_size()//2,get_world_size()//2)
    while num_items(Items.Gold) - start < N:
        if num_items(Items.Weird_Substance) < 10000:
            make_weird()
        if get_entity_type() != Entities.Hedge:
            if get_entity_type() == Entities.Treasure:
                harvest()
            make_maze()
        for i in range(max_drones()-num_drones()):
            spawn_drone(solve_maze)

def make_maze(W=get_world_size()):
    till()
    plant(Entities.Bush)
    substance = W * 2**(num_unlocked(Unlocks.Mazes) - 1)
    use_item(Items.Weird_Substance, substance)

def solve_maze(last=None, depth=0):
    if get_entity_type() != Entities.Hedge or depth > 900:
        harvest()
        return True
    seenit = [opposite[last]]
    for i in range(3):
        while True:
            dirn = directions[random()*4.0//1]
            if dirn not in seenit:
                seenit.append(dirn)
                break
        if move(dirn):
            if solve_maze(dirn, depth+1):
                return
            move(opposite[dirn])

if __name__ == '__main__':
    start = num_items(Items.Gold)
    make_gold(10000)
    print(num_items(Items.Gold) - start)
    clear()
