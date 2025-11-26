MILLION = 1000000
BILLION = 1000 * MILLION

def short_str(x):
    if x in item_to_entity:
        x = item_to_entity[x]
    if x in _short_str:
        x = _short_str[x]
    return x

def pp(x, end=None):
    quick_print(x)

def print_array(a):
    w = get_world_size()
    for i in range(w):
        s = ''
        for j in range(w):
            s += short_str(a[j][w-i-1]) + ' '
        quick_print(s)

def print_flat(a):
    s = ''
    for row in a:
        for item in row:
            s += short_str(item) + ' '
        s += ' '
    quick_print(s)

def do_on_path_single(func, W=get_world_size()):
    while True:
        success = True
        for i in range(W):
            dirn = East
            if i % 2:
                dirn = West
            for j in range(W):
                success = not func(W) and success
                if j < W - 1:
                    move(dirn)
            move(North)
        if success:
            break

def make_do_on_row(func):

    def do_on_row():
        fail = False
        for i in range(get_world_size()):
            fail = func() or fail
            if i + 1 < get_world_size():
                move(East)
        return

    return do_on_row

def do_on_path_drones(func, W=get_world_size()):
    move_to_origin()
    drones = []
    for i in range(get_world_size()):
        drones.append(None)
    for i in range(get_world_size()):
        if drones[i] != None:
            wait_for(drones[i])
        d = spawn_drone(make_do_on_row(func))
        drones[i] = d
        move(North)
    return drones

do_on_path = do_on_path_drones

def till_if_necessary():
    if get_ground_type() != Grounds.Soil:
        till()

def move_to_south():
    while get_pos_y():
        move(South)

def move_to_west():
    while get_pos_x():
        move(West)

def move_to_north(W=get_world_size()):
    while get_pos_y() + 1 < W:
        move(North)

def move_to_east(W=get_world_size()):
    while get_pos_x() + 1 < W:
        move(East)

def move_to_origin():
    move_to_south()
    move_to_west()

def move_to_end(W=get_world_size()):
    move_to_north(W)
    move_to_east(W)

def move_to(i, j):
    x, y = get_pos_x(), get_pos_y()
    if i != None and x < i:
        for k in range(i - x):
            move(East)
    if i != None and x > i:
        for k in range(x - i):
            move(West)
    if j != None and y < j:
        for k in range(j - y):
            move(North)
    if j != None and y > j:
        for k in range(y - j):
            move(South)

def move_by(i, j):
    job = [(East, West), i], [(North, South), j]
    for dirns, n in job:
        if n != None:
            dirn = dirns[n < 0]
            for k in range(abs(n)):
                move(dirn)

def product(a, b):
    result = []
    for i in a:
        for j in b:
            result.append((i, j))
    return result

def any(bools):
    for b in bools:
        if b:
            return True
    return False

def sum(x):
    tot = 0
    for i in x:
        tot += i
    return tot

def mean(x):
    return sum(x) / len(x)

def make_array(shape, item=None):
    array, col = [], []
    for i in range(shape[1]):
        col.append(item)
    for i in range(shape[0]):
        array.append(col[:])
    return array

def make_array_initfunc(shape, init):
    array = []
    for i in range(shape[0]):
        array.append([])
        for _ in range(shape[1]):
            array[i].append(init())
    return array

def first(iterable):
    for i in iterable:
        return i

def firstkey(dct):
    return first(dct.keys())

def firstvalue(dct):
    return first(dct.values())

def partial1(func, arg):

    def newfunc():
        return func(arg)

    return newfunc

item_to_entity = {
    Items.Hay: Entities.Grass,
    Items.Wood: Entities.Bush,
    Items.Carrot: Entities.Carrot,
    Items.Pumpkin: Entities.Pumpkin,
    Items.Cactus: Entities.Cactus,
    None: None,
}

_short_str = {
    None: '-',
    Entities.Grass: 'G',
    Entities.Bush: 'B',
    Entities.Tree: 'T',
    Entities.Carrot: 'C',
    Entities.Pumpkin: 'P',
    Entities.Cactus: 'X',
    Entities.Sunflower: 'S',
}

def lots_of_items(n=BILLION, exclude=[]):
    items = {
        Items.Hay: 0,
        Items.Wood: 0,
        Items.Carrot: 0,
        Items.Pumpkin: 0,
        Items.Cactus: 0,
        Items.Bone: 0,
        Items.Weird_Substance: 0,
        Items.Gold: 0,
        Items.Power: 0,
    }
    for item in items:
        if item not in exclude:
            items[item] = n
    return items

def assert(cond):
    if not cond:
        foo()


def harvest_if_ready():
    if can_harvest():
        harvest()

def wait_and_harvest():
    while not can_harvest():
        pass
    harvest()

if __name__ == '__main__':
    clear()
    #move_to(1,None)
    #do_a_flip()
    #move_to(2,None)
    #do_a_flip()
    move_to(2, 2)
    move_by(-1, -2)
    do_a_flip()
