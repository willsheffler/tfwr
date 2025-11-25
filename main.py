from make_stuff import *
from cactus import *
from maze import *
from bones import *
from pumpkin import *

def main():
    while True:
        clear()
        job = pick_job()
        job()
        
def pick_job():
    if num_items(Items.Power) < 10000:
        make_power()
    counts = [
        (100*num_items(Items.Hay), grow_simple(Entities.Grass)),
        (num_items(Items.Carrot ), grow_simple(Entities.Carrot)),
        (num_items(Items.Pumpkin), make_pumpkin),
        (num_items(Items.Wood), make_wood),
        (num_items(Items.Cactus), make_cactus),
        #(1000*num_items(Items.Weird_Substance), make_weird),
        (100*num_items(Items.Gold), make_gold),
        (100*num_items(Items.Bone), make_bones),
    ]
    return min(counts)[-1]

main()












