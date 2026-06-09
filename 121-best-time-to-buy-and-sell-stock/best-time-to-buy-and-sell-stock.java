import java.util.Scanner;

class Solution {

    public int maxProfit(int[] prices) {

        int min = prices[0];   
        int profit = 0;       

        for(int i = 1; i < prices.length; i++) {

            if(prices[i] < min) {
                min = prices[i];
            }

            int currentProfit = prices[i] - min;

            if(currentProfit > profit) {
                profit = currentProfit;
            }
        }

        return profit;
    }
}

public class Main {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();          
        int[] prices = new int[n];

        
        for(int i = 0; i < n; i++) {
            prices[i] = sc.nextInt();
        }

        Solution obj = new Solution();
        int result = obj.maxProfit(prices);

        System.out.println(result);
    }
}