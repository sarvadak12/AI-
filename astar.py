import heapq

goal = [1,2,3,4,5,6,7,8,0]

# Heuristic → count wrong tiles
def h(state):
    #return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal[i])
    cnt =0
    for i in range(9):
        if(state[i]!=0 and state[i]!=goal[i]):
            cnt+=1
    return cnt

# Print matrix nicely
def print_state(s):
    print(s[0:3])
    print(s[3:6])
    print(s[6:9])

# Get neighbors with move names
def neighbors(state):
    res = []
    i = state.index(0)
    r, c = i // 3, i % 3

    moves = [
        (-1, 0, "UP"),
        ( 1, 0, "DOWN"),
        ( 0,-1, "LEFT"),
        ( 0, 1, "RIGHT")
    ]

    for dr, dc, name in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new = state[:]
            ni = nr * 3 + nc
            new[i], new[ni] = new[ni], new[i]
            res.append((new, name))

    return res


def astar(start):
    heap = []
    visited = set()

    heapq.heappush(heap, (h(start), 0, start))

    step = 1

    while heap:
        f, g, current = heapq.heappop(heap)

        if tuple(current) in visited:
            continue
        visited.add(tuple(current))

        print(f"\n===== STEP {step} =====")
        print("CURRENT STATE:")
        print_state(current)
        print(f"g={g}, h={h(current)}, f={f}")

        if current == goal:
            print("\n🎯 GOAL REACHED")
            return

        print("\nPOSSIBLE MOVES:")

        for nbr, move in neighbors(current):
            g_new = g + 1
            h_new = h(nbr)
            f_new = g_new + h_new

            print(f"\nMove: {move}")
            print_state(nbr)
            print(f"g={g_new}, h={h_new}, f={f_new}")

            if tuple(nbr) not in visited:
                heapq.heappush(heap, (f_new, g_new, nbr))

        # Show next chosen state
        if heap:
            best_f, best_g, best_state = heap[0]
            print("\n➡️ NEXT STATE CHOSEN (lowest f):")
            print_state(best_state)
            print(f"g={best_g}, h={h(best_state)}, f={best_f}")

        step += 1


# Start state
start = [1,2,3,4,0,6,7,5,8]

astar(start)
        