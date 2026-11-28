class Solution:
    def climbStairs(self, n: int) -> int:
        # Base case 
        # There is 1 ways to climb 1 stairs
        # There is 2 ways to climb 2 stairs

        if n <= 2:
            return n

        # Store the number of ways we can climb the staris 
        prev_two = 1
        prev_one = 2

        # Calculate the number of ways to reach the current stair 
        for stair in range(3, n + 1):


            current = prev_two + prev_one 

            prev_two = prev_one
            prev_one = current

        return prev_one
