import java.util.*;

public class DVR {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter no. of routers: ");
        int n = sc.nextInt();

        int[][] subnet = new int[n][n];
        int[][] delay = new int[n][n];
        int[] edelay = new int[n];
        int[] ndelay = new int[n];
        int[] line = new int[n];

        System.out.println("Enter subnet matrix:");
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                subnet[i][j] = sc.nextInt();
            }
        }

        System.out.println("The Subnet is:");
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                System.out.print(subnet[i][j] + "\t");
            }
            System.out.println();
        }

        System.out.print("Enter Source node: ");
        int s = sc.nextInt();

        if (s < 0 || s >= n) {
            System.out.println("Invalid source node.");
            return;
        }

        for (int i = 0; i < n; i++) {
            if (subnet[s][i] == 1 && i != s) {
                System.out.println("Enter delay vectors for neighbour router-" + i);
                for (int j = 0; j < n; j++) {
                    delay[i][j] = sc.nextInt();
                }

                System.out.print("Enter stimulated delay from source-" + s + " to neighbour-" + i + ": ");
                edelay[i] = sc.nextInt();
            }
        }

        for (int i = 0; i < n; i++) {
            ndelay[i] = Integer.MAX_VALUE;
            line[i] = -1;
        }

        ndelay[s] = 0;
        line[s] = s;

        for (int i = 0; i < n; i++) {
            if (i == s) {
                continue;
            }

            int best = Integer.MAX_VALUE;
            int bestNeighbour = -1;

            for (int j = 0; j < n; j++) {
                if (subnet[s][j] == 1 && j != s) {
                    int candidate = edelay[j] + delay[j][i];
                    if (candidate < best) {
                        best = candidate;
                        bestNeighbour = j;
                    }
                }
            }

            if (bestNeighbour != -1) {
                ndelay[i] = best;
                line[i] = bestNeighbour;
            }
        }

        System.out.println("The new delay vector from source " + s + " is:");
        System.out.println("DEST\tDELAY\tLINE");
        System.out.println("----\t-----\t----");

        for (int i = 0; i < n; i++) {
            String delayValue = ndelay[i] == Integer.MAX_VALUE ? "INF" : String.valueOf(ndelay[i]);
            String nextHop = line[i] == -1 ? "-" : String.valueOf(line[i]);
            System.out.println(i + "\t" + delayValue + "\t" + nextHop);
        }

        sc.close();
    }
}