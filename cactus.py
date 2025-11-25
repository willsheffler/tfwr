from util import *

def plant_cactus():
    W = get_world_size()
    def plant_cactus():
        till_if_necessary()
        plant(Entities.Cactus)
    do_on_path(plant_cactus, W)
    #move_to_end()
    #while not can_harvest():
    #    pass

def make_cactus_single():
    W = get_world_size()
    plant_cactus()
    for i in range(W):
        move_to_origin()
        for j in range(W):
            move_to_west()
            for k in range(W):
                for dirn in (East, North):
                    m = measure(dirn)
                    if m != None and m < measure():
                        swap(dirn)
                move(East)
            move(North)
    move_to_origin()
    harvest()
    foo()

def make_cactus_drones():
    set_world_size(31)
    plant_cactus()
    def sort_cactus():
        swapped = False
        for dirn in (East, North):
            m = measure(dirn)
            if m != None and m < measure():
                swap(dirn)        
                swapped = True
        for dirn in (West, South):
            m = measure(dirn)
            if m != None and m > measure():
                swap(dirn)
                swapped = True
        return swapped
    for i in range(88888888):
        drones = do_on_path(sort_cactus)
        if i > get_world_size():
            result = []
            for d in drones:
                result.append(wait_for(d))
            if not any(result):
                break
    harvest()
    set_world_size(32)

make_cactus = make_cactus_drones

def make_weird():
    from make_stuff import one_harvest
    move(North)
    move(East)
    for i in range(1, get_world_size(),3):
        for j in range(1, get_world_size(),3):
            use_item(Items.Weird_Substance)
            for k in range(3):
                move(East)    
        for k in range(3):
            move(North)      
    move_to_origin()
    do_on_path(one_harvest)
    
if __name__ == '__main__':
    #set_world_size(12)
    make_cactus()