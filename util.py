def do_on_path_single(func, W=get_world_size()):
    while True:
        success = True
        for i in range(W):
            dirn = East
            if i%2: 
                dirn = West
            for j in range(W):
                success = not func(W) and success
                if j < W-1:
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

def move_to(i,j):
    x, y = get_pos_x(), get_pos_y()
    if i != None and x < i:
        for k in range(i-x):
            move(East)
    if i != None and x > i:
        for k in range(x-i):
            move(West)
    if j != None and y < j:
        for k in range(j-y):
            move(North)
    if j != None and y > j:
        for k in range(y-j):
            move(South)    

def move_by(i, j):
    job = [(East,West),i], [(North,South),j]
    for dirns, n in job:
        if n != None:
            dirn = dirns[n<0]
            for k in range(abs(n)):
                move(dirn)

def product(a, b):
    result = []
    for i in a:
        for j in b:
            result.append((i,j))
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

if __name__ == '__main__':
    clear()
    #move_to(1,None)
    #do_a_flip()
    #move_to(2,None)
    #do_a_flip()
    move_to(2,2)
    move_by(-1,-2)
    do_a_flip()
