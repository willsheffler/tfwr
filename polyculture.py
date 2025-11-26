from util import *

# 4x8 threads, carrots:
# 1:322.65  2:319.5   11:328.8  100:626
def polygrow_one(quota, lb, ub, w, ntries):
    ub = ub or (w, w)
    plan = make_array_initfunc((w, w), list)
    needplant = plant_needed(quota)
    while needplant:
        for i in range(lb[0], ub[0]):
            for j in range(lb[1], ub[1]):
                move_to(i, j)
                till_if_necessary()
                if plan[i][j]:
                    planned = plan[i][j][0]
                    if planned != get_entity_type():
                        harvest_if_ready()
                        plant(planned)
                    if planned == needplant:
                        ctype, (x, y) = get_companion()
                        plan[i][j].pop()
                        plan[x][y].pop()
                        wait_and_harvest()
                    else:
                        continue
                if plant_new(needplant, plan, ntries, lb, ub):
                    ctype, (x, y) = get_companion()
                    plan[i][j].append(needplant)
                    plan[x][y].append(ctype)
                    assert (get_entity_type() == needplant)
        needplant = plant_needed(quota)
        # quick_print(needplant)
        # print_plan(plan)
        # print_array(get_planted())
        # check_plan(plan, needplant)

def polygrow_one_func(quota, lb, ub, w, ntries):

    def func():
        return polygrow_one(quota, lb, ub, w, ntries)

    return func

def polygrow(quota, ndrones=1, w=get_world_size(), ntries=3):
    quick_print('ntries', ntries)
    m, n = 4, 8
    job = None
    for i in range(m):
        for j in range(n):
            lb = w // m * (i+0), w // n * (j+0)
            ub = w // m * (i+1), w // n * (j+1)
            job = polygrow_one_func(quota, lb, ub, w, ntries)
            if i != m - 1 or j != n - 1:
                spawn_drone(job)
    job()

def plant_new(needplant, plan, ntries, lb, ub):
    if get_entity_type() not in (None, needplant):
        harvest()
    for _ in range(ntries):
        plant(needplant)
        if companion_ok(plan, lb, ub):
            return True
    harvest()

def check_plan(plan, needplant):
    orig = get_pos_x(), get_pos_y()
    for i in range(len(plan)):
        for j in range(len(plan)):
            if plan[i][j] and plan[i][j][0] == needplant:
                assert (len(plan[i][j]) == 1)
                move_to(i, j)
                if get_entity_type() != needplant:
                    check_plan_failed1()
                ctype, (x, y) = get_companion()
                if not plan[x][y] or plan[x][y][0] != ctype:
                    quick_print('problem', i, j, 'plan', x, y)
                    quick_print('shold be', ctype, 'but is', plan[x][y])
                    print_plan(plan)
                    check_plan_failed2()
    move_to(orig[0], orig[1])

def get_planted():
    orig = get_pos_x(), get_pos_y()
    w = get_world_size()
    planted = []
    for i in range(w):
        planted.append([])
        for j in range(w):
            move_to(i, j)
            planted[i].append(get_entity_type())
    move_to(orig[0], orig[1])
    return planted

def print_plan(plan):
    for i in range(len(plan)):
        s = ''
        for j in range(len(plan)):
            x, y = j, len(plan) - i - 1
            if plan[x][y]:
                for k in plan[x][y]:
                    s += short_str(k)
                s += '   '
            else:
                s += '-   '
        quick_print(s)

def companion_ok(plan, lb=None, ub=None):
    ctype, (x, y) = get_companion()
    if lb:
        if x not in range(lb[0], ub[0]):
            return False
        if y not in range(lb[1], ub[1]):
            return False
    if not plan[x][y]:
        return True
    return plan[x][y][0] == ctype

def plant_with_checks(entity):
    if entity in item_to_entity:
        entity = item_to_entity[entity]
    cost = get_cost(entity)
    entity = item_needed(cost) or entity
    # quick_print('cost', entity, cost)
    if entity != Entities.Grass:
        till_if_necessary()
    plant(entity)

def item_needed(quota):
    for item in quota:
        if num_items(item) < quota[item]:
            return item

def plant_needed(quota):
    return item_to_entity[item_needed(quota)]

if __name__ == '__main__':
    # set_world_size(8)
    # target = {Items.Hay: num_items(Items.Hay) + BILLION}
    # target = {Items.Carrot: num_items(Items.Carrot) + BILLION}
    target = {Items.Carrot: num_items(Items.Wood) + BILLION}
    polygrow(target)
