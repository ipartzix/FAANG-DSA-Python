class Solution:
    def findPairsWithGivenSum(
        self, target: int, head: Optional["Node"]
    ) -> List[List[int]]:
        left = head          # Left pointer starts at head (smallest element)
        right = head         # Right pointer will move to tail (largest element)
        ans = []            # List to store all valid pairs
        
        # Move right pointer to the end of the list
        while right.next:
            right = right.next
        
        # Use two pointers to find pairs
        while left is not None and right is not None and left.data < right.data:
            total = left.data + right.data  # Calculate sum of current pair
            
            if total == target:
                # Found a valid pair, add to results
                ans.append([left.data, right.data])
                left = left.next     # Move left pointer forward
                right = right.prev   # Move right pointer backward
            elif total > target:
                # Sum is too large, move right pointer to smaller element
                right = right.prev
            else:
                # Sum is too small, move left pointer to larger element
                left = left.next
        
        return ans