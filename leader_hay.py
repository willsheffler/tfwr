# leaderboard_run(Leaderboards.Hay, filename, speedup)
# Success Condition: num_items(Items.Hay) >= 2_000_000_000

from leaderboard import leader_test

TARGET = 2000 * MILLION

def farm_hay_row():
    while num_items(Items.Hay) < TARGET:
        harvest()
        move(East)

def leader_hay():
    for i in range(31):
        spawn_drone(farm_hay_row)
        move(North)
    farm_hay_row()

if __name__ == '__main__':
    leader_hay()
