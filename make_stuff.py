from util import do_on_path, till_if_necessary

def make_wood():
    def one_wood():
        one_harvest()
        if get_pos_x()%2 == get_pos_y()%2:
            till_if_necessary()
            plant(Entities.Tree)
        elif get_pos_x()%2: 
            till_if_necessary()
            plant(Entities.Carrot)
    for i in range(10):
        do_on_path(one_wood)
    do_on_path(one_harvest)


def grow_simple(entity, repeat=10):   
    def grow_simple_func():
        def func():
            if can_harvest():
                harvest()
                if entity != Entities.Grass:
                    till_if_necessary()
                    plant(entity)
        for i in range(repeat):
            do_on_path(func)
        do_on_path(one_harvest)
    return grow_simple_func
       
def make_power_complicated():
    def plant_sunflower():
        till_if_necessary()
        plant(Entities.Sunflower)
    do_on_path(plant_sunflower)
    for petals in range(15,6,-1):
        def one_sunflower():
            if measure() == petals:
                while not can_harvest():
                    do_a_flip()
                harvest()
        do_on_path(one_sunflower)
            
        
def one_harvest(W=None,i=None,j=None):
    if can_harvest():
        harvest()

if __name__ == '__main__':
    clear()
    grow_simple(Entities.Grass,2)()
    grow_simple(Entities.Carrot)()
    make_wood()
    foo()







