from util import *
from make_stuff import *
from power import make_power

def make_bones(W=get_world_size()):
    if num_items(Items.Power) < 10000:
        make_power()
    clear()
    change_hat(Hats.Dinosaur_Hat)
    ntail, apple, hunt = 1, measure(), True
    while move(get_move(hunt,ntail,apple)):
        if get_entity_type() == Entities.Apple:
            ntail, apple = ntail+1, measure()
            hunt = should_hunt(ntail, apple)
    harvest()

def should_hunt(ntail,apple):
    w,i,j = get_world_size(), get_pos_x(), get_pos_y()
    x, y = apple
    return True

def get_move(hunt, ntail, apple):
    if hunt:
        return hunt_move(ntail, apple)
    return hcycle_move()

def hunt_move(ntail, apple):
    w,i,j = get_world_size(), get_pos_x(), get_pos_y()
    x, y = apple
    if i < w-1:
        if j in (1,w-1) and abs(x - i) > 1:
            if can_move(East):
                if w**2 - ntail > 8*w:
                    return East
    return hcycle_move()

def hcycle_move():
    w,i,j = get_world_size(), get_pos_x(), get_pos_y()
    if j == 0:
        if i == 0:
            return North
        return West
    if j == w-1:
        if i % 2:
            return South
        return East
    if j == 1:
        if i == w-1:
            return South
        if i % 2:
            return East
        return North
    if i % 2:
        return South
    return North

if __name__ == '__main__':
    #set_world_size(8)
    while True:
        make_bones()
