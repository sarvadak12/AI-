import java.util.*;

public class DFSMatrix {

    static void dfs(int v, int n, int[][] adj, boolean[] visited) {

        System.out.print(v + " -> ");
        visited[v] = true;

        for (int i = 0; i < n; i++) {
            if (adj[v][i] == 1 && !visited[i]) 
            {
                dfs(i, n, adj, visited);
            }
        }
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        int[][] adj = new int[n][n];

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                adj[i][j] = sc.nextInt();
            }
        }

        int start = sc.nextInt();

        boolean[] visited = new boolean[n];

        System.out.print("DFS Traversal: ");
        dfs(start, n, adj, visited);
        System.out.println("END");

        sc.close();
    }
}

import java.util.*;

public class BFSMatrix {

    static void bfs(int start, int n, int[][] adj) 
    {
        boolean[] visited = new boolean[n];
        Queue<Integer> q = new LinkedList<>();

        q.add(start);
        visited[start] = true;

        while (!q.isEmpty()) {
            int v = q.poll();
            System.out.print(v + " -> ");

            for (int i = 0; i < n; i++) {
                if (adj[v][i] == 1 && !visited[i]) 
                    {
                    q.add(i);
                    visited[i] = true;
                }
            }
        }
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        int[][] adj = new int[n][n];

        // input adjacency matrix
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                adj[i][j] = sc.nextInt();
            }
        }

        int start = sc.nextInt();

        System.out.print("BFS Traversal: ");
        bfs(start, n, adj);
        System.out.println("END");

        sc.close();
    }
}
import java.util.*;

public class DFSStackLikeBFS {

    static void dfs(int start, int n, int[][] adj) {

        boolean[] visited = new boolean[n];
        Stack<Integer> stack = new Stack<>();

        stack.push(start);
        visited[start] = true;

        while (!stack.isEmpty()) {

            int v = stack.pop();
            System.out.print(v + " -> ");

            for (int i = n - 1; i >= 0; i--) {
                if (adj[v][i] == 1 && !visited[i]) {
                    stack.push(i);
                    visited[i] = true;
                }
            }
        }
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        int[][] adj = new int[n][n];

        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                adj[i][j] = sc.nextInt();

        int start = sc.nextInt();

        System.out.print("DFS Traversal: ");
        dfs(start, n, adj);
        System.out.println("END");

        sc.close();
    }
}