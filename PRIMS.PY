INF = 999999
n = int(input("Enter number of vertices: "))
graph = []

print("Enter adjacency matrix:")
for i in range(n):
    rows = []                 
    for j in range(n):
        val = int(input("enter"))
        rows.append(val)     # append value to row
    graph.append(rows)       # append row to graph


visited = [0]*n

visited[0] = 1

edge_count = 0
total_weight = 0

print("Edge : Weight")

while edge_count < n-1:

    minimum = INF
    x = 0
    y = 0

    for i in range(n):
        if visited[i] == 1:
            for j in range(n):
                if visited[j] == 0 and graph[i][j] != 0:
                    if graph[i][j] < minimum:
                        minimum = graph[i][j]
                        x = i
                        y = j

    print(x, "-", y, ":", graph[x][y])

    total_weight = total_weight + graph[x][y]
    visited[y] = 1
    edge_count = edge_count + 1

print("Total minimum weight =", total_weight)



arr = [23 , 54,1 ,2,33]
for i in range(len(arr)):
    min = i
    for j in range(i+1,len(arr)):
        if arr[j] < arr[min]:
            min = j
arr[i],arr[min] = arr[min] , arr[i]
    
print(arr)
        