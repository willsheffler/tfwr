from util import *

def one_make_power():
    while num_items(Items.Power) < 20000:
        till_if_necessary()
        if get_entity_type() != Entities.Sunflower:
            plant(Entities.Sunflower)
        else:
            while not can_harvest():
               if get_water() < 0.5:
                    use_item(Items.Water)         
            harvest()
            plant(Entities.Sunflower)
        move(East)

def make_power():
    clear()
    drones = []
    for i in range(get_world_size()-1):
        drones.append(spawn_drone(one_make_power))
        move(North)
    one_make_power()
    for d in drones:
        if d != None:
            wait_for(d)
    clear()

if __name__ == '__main__':
    make_power()