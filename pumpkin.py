from util import *
from power import *
    
def make_pumpkin_drones(N=1000000):
    set_world_size(29)
    target = num_items(Items.Pumpkin) + N
    for k in range(2):
        for i in range(1,29,7):
            for j in range(1,29,7):
                move_to(i,j)
                spawn_drone(make_pumpkin_6(target,i,j))
        do_a_flip()
    while num_items(Items.Pumpkin) < target:
        pass

def make_pumpkin_6(target, x, y):
    def func():
        while num_items(Items.Pumpkin) < target:
            ready = True
            for i,j in product(range(6),range(6)):
                move_to(x+i,y+j)
                if get_entity_type()!=Entities.Pumpkin:
                    till_if_necessary()
                    plant(Entities.Pumpkin)
                ready = ready and can_harvest()
            if ready:
                harvest()
    return func

def one_pumpkin():
    till_if_necessary()
    if get_entity_type() != Entities.Pumpkin:
        dead = get_entity_type() == Entities.Dead_Pumpkin
        plant(Entities.Pumpkin)
        return True
    return False

def make_pumpkin_single():
    for i in range(3):
        do_on_path(one_pumpkin)
        harvest()

make_pumpkin = make_pumpkin_drones

if __name__=='__main__':
    clear()
    #set_world_size(6)
    while True:
        if num_items(Items.Power) < 20000:
            make_power()
        make_pumpkin()


    