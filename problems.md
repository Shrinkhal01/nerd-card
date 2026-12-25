# Blind 75

75 well-known interview problems. `nerd` reads this file.

* The most useful problem of each topic comes first, and the topics take turns.
* A ticked box means "solved before", so the problem can come up for a redo.
* "Idea" is hidden until you ask for it.
* "Link" is a free page for a problem that costs money on LeetCode.

## Arrays and hashing
- [x] LC 1: Two Sum (Easy)
  Idea: Keep the numbers you have seen in a hash map. For each number, look for target minus number. O(n) time, O(n) memory.
- [ ] LC 238: Product of Array Except Self (Medium)
  Idea: Walk from the left with the product of everything before, then from the right with the product of everything after. O(n) time, O(1) extra memory.
- [x] LC 49: Group Anagrams (Medium)
  Idea: Words with the same sorted letters belong together. The sorted word is the key of a hash map. O(n x k log k) time for words of length k.
- [ ] LC 128: Longest Consecutive Sequence (Medium)
  Idea: Put all numbers in a set. Start counting only where number - 1 is missing. O(n) time, O(n) memory.
- [x] LC 217: Contains Duplicate (Easy)
  Idea: Put each number in a set. If it is already there, you found a duplicate. O(n) time, O(n) memory.
- [ ] LC 242: Valid Anagram (Easy)
  Idea: Count the letters of both words. The counts must be equal. O(n) time, O(1) memory for 26 letters.
- [ ] LC 271: Encode and Decode Strings (Medium)
  Idea: Write the length and a mark before each word, like 4#code. Then the word may contain any letter. O(n) time.
  Link: https://neetcode.io/problems/string-encode-and-decode

## Two pointers
- [x] LC 15: 3Sum (Medium)
  Idea: Sort. Fix one number, then move two pointers towards each other. Skip equal numbers. O(n^2) time.
- [x] LC 11: Container With Most Water (Medium)
  Idea: Start with the widest container. Move the pointer at the shorter line, because only a higher line can help. O(n) time, O(1) memory.
- [x] LC 125: Valid Palindrome (Easy)
  Idea: One pointer from each end. Skip everything that is not a letter or a digit. O(n) time, O(1) memory.

## Sliding window
- [x] LC 3: Longest Substring Without Repeating Characters (Medium)
  Idea: Grow to the right. When a letter repeats, move the left side past its last place. O(n) time.
- [ ] LC 121: Best Time to Buy and Sell Stock (Easy)
  Idea: Remember the lowest price so far. The profit of today is price minus lowest. O(n) time, O(1) memory.
- [x] LC 76: Minimum Window Substring (Hard)
  Idea: Grow until every needed letter is inside, then shrink from the left and keep the smallest window. O(n + m) time.
- [x] LC 424: Longest Repeating Character Replacement (Medium)
  Idea: A window is fine while its length minus its most frequent letter is at most k. Otherwise move the left side. O(n) time.

## Stack
- [x] LC 20: Valid Parentheses (Easy)
  Idea: Push every opening bracket. A closing bracket must match the top. At the end the stack must be empty. O(n) time, O(n) memory.

## Binary search
- [x] LC 33: Search in Rotated Sorted Array (Medium)
  Idea: One half is always sorted. If the target lies in it, search there, otherwise in the other half. O(log n) time.
- [x] LC 153: Find Minimum in Rotated Sorted Array (Medium)
  Idea: Compare the middle with the right end. If the middle is larger, the minimum is to its right. Otherwise it is the middle or to its left. O(log n) time.

## Linked lists
- [x] LC 206: Reverse Linked List (Easy)
  Idea: Walk once with three names: previous, current, next. Turn each arrow around. O(n) time, O(1) memory.
- [x] LC 141: Linked List Cycle (Easy)
  Idea: Slow moves 1 step, fast moves 2. If they meet, there is a cycle. O(n) time, O(1) memory.
- [x] LC 143: Reorder List (Medium)
  Idea: Find the middle, reverse the second half, then take one node from each half in turn. O(n) time, O(1) memory.
- [x] LC 19: Remove Nth Node From End of List (Medium)
  Idea: Send one pointer n steps ahead, then move both. At the end the second one stands before the node. Use a dummy start node. O(n) time.
- [x] LC 21: Merge Two Sorted Lists (Easy)
  Idea: Use a dummy start node and always append the smaller front node. O(n + m) time, O(1) memory.
- [ ] LC 23: Merge k Sorted Lists (Hard)
  Idea: Keep the front node of every list in a min-heap. Take the smallest and push its next node. O(n log k) time, O(k) memory.

## Trees
- [x] LC 104: Maximum Depth of Binary Tree (Easy)
  Idea: 1 + the larger depth of the two children. An empty tree has depth 0. O(n) time.
- [x] LC 98: Validate Binary Search Tree (Medium)
  Idea: Pass a lower and an upper limit down. Checking only the direct children is wrong. O(n) time.
- [ ] LC 102: Binary Tree Level Order Traversal (Medium)
  Idea: BFS with a queue. The size of the queue at the start of a round is one level. O(n) time.
- [ ] LC 235: Lowest Common Ancestor of a Binary Search Tree (Medium)
  Idea: Both values smaller: go left. Both larger: go right. Otherwise this node is the answer. O(height) time.
- [ ] LC 105: Construct Binary Tree from Preorder and Inorder Traversal (Medium)
  Idea: The first preorder value is the root. Its place in inorder splits left and right. Keep the places in a hash map. O(n) time.
- [ ] LC 230: Kth Smallest Element in a BST (Medium)
  Idea: In-order (left, node, right) gives the values sorted. Stop at number k. O(height + k) time.
- [ ] LC 124: Binary Tree Maximum Path Sum (Hard)
  Idea: A node gives its parent value + the better child, and a negative child counts as 0. The answer is the largest value + left + right. O(n) time.
- [x] LC 100: Same Tree (Easy)
  Idea: Both empty: same. One empty or different values: not the same. Otherwise compare both pairs of children. O(n) time.
- [x] LC 226: Invert Binary Tree (Easy)
  Idea: Swap the two children, then do the same in both. O(n) time.
- [ ] LC 572: Subtree of Another Tree (Easy)
  Idea: At every node ask: is it the same tree as the small one? So it is LC 100, called many times. O(n x m) time.
- [ ] LC 297: Serialize and Deserialize Binary Tree (Hard)
  Idea: Write preorder with a mark for every empty child. Read it back in the same order. O(n) time.

## Tries
- [ ] LC 208: Implement Trie (Prefix Tree) (Medium)
  Idea: Each node has a map from letter to child, and a flag for "a word ends here". O(length of the word) time.
- [ ] LC 211: Design Add and Search Words Data Structure (Medium)
  Idea: A trie. A dot tries every child, so the search is recursive.
- [ ] LC 212: Word Search II (Hard)
  Idea: Put all words in one trie and walk grid and trie together. Stop when no word starts like this.

## Heaps
- [ ] LC 347: Top K Frequent Elements (Medium)
  Idea: Count with a hash map, then keep a min-heap with only k entries. O(n log k) time.
- [ ] LC 295: Find Median from Data Stream (Hard)
  Idea: A max-heap for the smaller half and a min-heap for the larger half. The median is on top. Adding is O(log n), reading is O(1).

## Backtracking
- [x] LC 79: Word Search (Medium)
  Idea: DFS from every cell. Mark the cell while you use it, and take the mark away on the way back. O(cells x 3^length) time.

## Graphs
- [x] LC 200: Number of Islands (Medium)
  Idea: Every unvisited piece of land: count 1 and flood the island with DFS or BFS. O(cells) time.
- [ ] LC 207: Course Schedule (Medium)
  Idea: Is there a cycle? Again and again take a course that needs nothing any more. If some are left over, there is a cycle. O(V + E) time.
- [ ] LC 133: Clone Graph (Medium)
  Idea: A hash map from each old node to its copy. If a copy exists, use it. Otherwise make it and copy the neighbours. O(V + E) time.
- [ ] LC 417: Pacific Atlantic Water Flow (Medium)
  Idea: Start at both oceans and walk uphill. The answer is every cell that both reach. O(cells) time.
- [ ] LC 323: Number of Connected Components in an Undirected Graph (Medium)
  Idea: Start with n groups. Every edge that joins two different groups makes it one less (union-find).
  Link: https://neetcode.io/problems/count-connected-components
- [ ] LC 261: Graph Valid Tree (Medium)
  Idea: A tree has exactly n - 1 edges and everything is connected. Check both. O(V + E) time.
  Link: https://neetcode.io/problems/valid-tree
- [ ] LC 269: Alien Dictionary (Hard)
  Idea: Compare neighbouring words: the first different letter gives an arrow. Then topological order. No answer if there is a cycle, or if abc comes before ab.
  Link: https://neetcode.io/problems/foreign-dictionary

## 1D dynamic programming
- [ ] LC 70: Climbing Stairs (Easy)
  Idea: ways(n) = ways(n - 1) + ways(n - 2). Keep only two numbers. O(n) time, O(1) memory.
- [ ] LC 322: Coin Change (Medium)
  Idea: best(a) = 1 + the smallest best(a - coin), and best(0) = 0. O(amount x coins) time.
- [ ] LC 198: House Robber (Medium)
  Idea: At each house: skip it, or take it + the best of two houses before. O(n) time, O(1) memory.
- [ ] LC 300: Longest Increasing Subsequence (Medium)
  Idea: best(i) = 1 + the largest best(j) with j before i and a smaller number. O(n^2) time. With binary search O(n log n).
- [ ] LC 139: Word Break (Medium)
  Idea: ok(i) is true if some ok(j) is true and the text from j to i is a word. O(n^2) looks into the set.
- [ ] LC 5: Longest Palindromic Substring (Medium)
  Idea: Every letter and every gap can be the middle. Grow to both sides while the letters are equal. O(n^2) time, O(1) memory.
- [ ] LC 152: Maximum Product Subarray (Medium)
  Idea: Keep the largest and the smallest product that end here, because a negative number swaps them. O(n) time, O(1) memory.
- [ ] LC 91: Decode Ways (Medium)
  Idea: ways(i) = ways(i - 1) if the digit is not 0, plus ways(i - 2) if the last two digits are 10 to 26. O(n) time.
- [ ] LC 213: House Robber II (Medium)
  Idea: House Robber twice: once without the first house, once without the last one. O(n) time.
- [ ] LC 647: Palindromic Substrings (Medium)
  Idea: Like LC 5: every successful step outwards counts one. O(n^2) time, O(1) memory.
- [ ] LC 377: Combination Sum IV (Medium)
  Idea: ways(t) = the sum of ways(t - number) over all numbers, and ways(0) = 1. The order counts. O(target x numbers) time.

## 2D dynamic programming
- [ ] LC 1143: Longest Common Subsequence (Medium)
  Idea: Equal letters: 1 + the diagonal. Different: the larger one of above and left. O(n x m) time.
- [ ] LC 62: Unique Paths (Medium)
  Idea: paths(cell) = above + left. The first row and the first column are 1. O(n x m) time.

## Greedy
- [ ] LC 53: Maximum Subarray (Medium)
  Idea: At each number: start new, or continue the old sum? Take the larger one. O(n) time, O(1) memory.
- [ ] LC 55: Jump Game (Medium)
  Idea: Remember the farthest place you can reach. If you stand beyond it, the answer is no. O(n) time, O(1) memory.

## Intervals
- [x] LC 56: Merge Intervals (Medium)
  Idea: Sort by start. If the next one starts before or at the last end, join them. O(n log n) time.
- [x] LC 57: Insert Interval (Medium)
  Idea: Copy all that end before the new one, join all that touch it, copy the rest. O(n) time.
- [ ] LC 435: Non-overlapping Intervals (Medium)
  Idea: Sort by end. Keep an interval if it starts at or after the last end, otherwise remove it. O(n log n) time.
- [ ] LC 253: Meeting Rooms II (Medium)
  Idea: Sort starts and ends separately. A start before the next end needs one more room, otherwise a room is free again. O(n log n) time.
  Link: https://neetcode.io/problems/meeting-schedule-ii
- [ ] LC 252: Meeting Rooms (Easy)
  Idea: Sort by start. If one starts before the last one ends, you cannot go to all. O(n log n) time.
  Link: https://neetcode.io/problems/meeting-schedule

## Matrix
- [ ] LC 48: Rotate Image (Medium)
  Idea: Swap across the diagonal, then reverse every row. O(cells) time, O(1) memory.
- [ ] LC 54: Spiral Matrix (Medium)
  Idea: Four walls: top, right, bottom, left. Walk along one side, then move its wall inwards. O(cells) time.
- [ ] LC 73: Set Matrix Zeroes (Medium)
  Idea: Use the first row and the first column as notes: this row, this column becomes zero. Two flags for these two themselves. O(1) memory.

## Bits
- [ ] LC 191: Number of 1 Bits (Easy)
  Idea: n & (n - 1) deletes the last 1. Count how often until n is 0.
- [x] LC 268: Missing Number (Easy)
  Idea: The sum 0 to n is n(n + 1) / 2. Subtract the sum of the array. O(n) time, O(1) memory.
- [ ] LC 338: Counting Bits (Easy)
  Idea: bits(i) = bits(i / 2), plus 1 if i is odd. O(n) time.
- [ ] LC 190: Reverse Bits (Easy)
  Idea: 32 times: shift the result to the left, add the last bit of n, shift n to the right.
- [ ] LC 371: Sum of Two Integers (Medium)
  Idea: XOR adds without the carry. AND, shifted left, is the carry. Repeat until the carry is 0.
