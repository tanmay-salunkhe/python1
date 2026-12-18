# 1. Second-largest unique element (without sort() or max())
def second_largest(nums):
    first = second = None

    for num in nums:
        if first is None or num > first:
            if num != first:
                second = first
            first = num
        elif num != first and (second is None or num > second):
            second = num

    return second


print(second_largest([10, 5, 8, 10, 3]))  # 8


# 2. All pairs with a given sum
def pairs_with_sum(nums, target):
    seen = set()
    pairs = set()

    for num in nums:
        needed = target - num
        if needed in seen:
            pairs.add((min(num, needed), max(num, needed)))
        seen.add(num)

    return list(pairs)


print(pairs_with_sum([1, 5, 7, -1, 5], 6))


# 3. Move zeros to the end (stable order)
def move_zeros(nums):
    position = 0

    for num in nums:
        if num != 0:
            nums[position] = num
            position += 1

    while position < len(nums):
        nums[position] = 0
        position += 1

    return nums


print(move_zeros([0, 1, 0, 3, 12]))


# 4. Missing number from 1 to N
def missing_number(nums, n):
    expected = n * (n + 1) // 2
    actual = sum(nums)
    return expected - actual


print(missing_number([1, 2, 4, 5], 5))


# 5. Duplicate elements without nested loops
def find_duplicates(nums):
    seen = set()
    duplicates = set()

    for num in nums:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)


print(find_duplicates([1, 2, 3, 2, 4, 1]))


# 6. First non-repeating character
from collections import Counter

def first_non_repeating(text):
    counts = Counter(text)

    for char in text:
        if counts[char] == 1:
            return char

    return None


print(first_non_repeating("swiss"))


# 7. Anagram check without sorted()
from collections import Counter

def are_anagrams(first, second):
    return Counter(first) == Counter(second)


print(are_anagrams("listen", "silent"))


# 8. Merge two sorted arrays without sort()
def merge_sorted(first, second):
    i = j = 0
    merged = []

    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            merged.append(first[i])
            i += 1
        else:
            merged.append(second[j])
            j += 1

    merged.extend(first[i:])
    merged.extend(second[j:])
    return merged


print(merge_sorted([1, 3, 5], [2, 4, 6]))


# 9. Rotate array right by K positions
def rotate_right(nums, k):
    if not nums:
        return nums

    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]


print(rotate_right([1, 2, 3, 4, 5], 2))


# 10. Intersection including duplicate occurrences
from collections import Counter

def intersection_with_duplicates(first, second):
    counts = Counter(first)
    result = []

    for num in second:
        if counts[num] > 0:
            result.append(num)
            counts[num] -= 1

    return result


print(intersection_with_duplicates([1, 2, 2, 3], [2, 2, 2, 3]))


# 11. Maximum sum contiguous subarray (Kadane's algorithm)
def max_subarray_sum(nums):
    if not nums:
        raise ValueError("Array must not be empty")

    current = best = nums[0]

    for num in nums[1:]:
        current = max(num, current + num)
        best = max(best, current)

    return best


print(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))


# 12. Longest substring without repeating characters
def longest_unique_substring(text):
    last_seen = {}
    left = 0
    best_length = 0
    best_start = 0

    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1

        last_seen[char] = right
        if right - left + 1 > best_length:
            best_length = right - left + 1
            best_start = left

    return text[best_start:best_start + best_length]


print(longest_unique_substring("abcabcbb"))


# 13. Longest common prefix
def longest_common_prefix(words):
    if not words:
        return ""

    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""

    return prefix


print(longest_common_prefix(["flower", "flow", "flight"]))


# 14. Group strings into anagram groups
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)

    for word in words:
        key = tuple(sorted(word))
        groups[key].append(word)

    return list(groups.values())


print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


# 15. Kth largest element in an unsorted array
import heapq

def kth_largest(nums, k):
    if k < 1 or k > len(nums):
        raise ValueError("k is out of range")

    return heapq.nlargest(k, nums)[-1]


print(kth_largest([3, 2, 1, 5, 6, 4], 2))


# 16. Balanced parentheses using a stack
def is_balanced(text):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []

    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0


print(is_balanced("{[()]}"))


# 17. All subarrays whose sum equals target
def subarrays_with_sum(nums, target):
    prefix_positions = {0: [-1]}
    prefix_sum = 0
    result = []

    for index, num in enumerate(nums):
        prefix_sum += num
        needed = prefix_sum - target

        for start_index in prefix_positions.get(needed, []):
            result.append(nums[start_index + 1:index + 1])

        prefix_positions.setdefault(prefix_sum, []).append(index)

    return result


print(subarrays_with_sum([1, 2, 3, -2, 2], 3))


# 18. Merge overlapping intervals
def merge_intervals(intervals):
    if not intervals:
        return []

    intervals = sorted(intervals, key=lambda item: item[0])
    merged = [list(intervals[0])]

    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])

    return merged


print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))


# 19. Search in a rotated sorted array
def search_rotated(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1


print(search_rotated([4, 5, 6, 7, 0, 1, 2], 0))


# 20. Longest consecutive sequence
def longest_consecutive(nums):
    values = set(nums)
    longest = 0

    for num in values:
        if num - 1 not in values:
            current = num
            length = 1

            while current + 1 in values:
                current += 1
                length += 1

            longest = max(longest, length)

    return longest


print(longest_consecutive([100, 4, 200, 1, 3, 2]))


# 21. Trapping rainwater
def trapped_water(heights):
    left, right = 0, len(heights) - 1
    left_max = right_max = water = 0

    while left < right:
        if heights[left] <= heights[right]:
            left_max = max(left_max, heights[left])
            water += left_max - heights[left]
            left += 1
        else:
            right_max = max(right_max, heights[right])
            water += right_max - heights[right]
            right -= 1

    return water


print(trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))


# 22. Median of two sorted arrays in O(log(min(m, n)))
def median_two_sorted(a, b):
    if len(a) > len(b):
        a, b = b, a

    m, n = len(a), len(b)
    low, high = 0, m

    while low <= high:
        cut_a = (low + high) // 2
        cut_b = (m + n + 1) // 2 - cut_a

        left_a = float("-inf") if cut_a == 0 else a[cut_a - 1]
        right_a = float("inf") if cut_a == m else a[cut_a]
        left_b = float("-inf") if cut_b == 0 else b[cut_b - 1]
        right_b = float("inf") if cut_b == n else b[cut_b]

        if left_a <= right_b and left_b <= right_a:
            if (m + n) % 2:
                return max(left_a, left_b)
            return (max(left_a, left_b) + min(right_a, right_b)) / 2

        if left_a > right_b:
            high = cut_a - 1
        else:
            low = cut_a + 1

    raise ValueError("Input arrays must be sorted")


print(median_two_sorted([1, 3], [2]))


# 23. Maximum product contiguous subarray
def max_product_subarray(nums):
    if not nums:
        raise ValueError("Array must not be empty")

    max_here = min_here = answer = nums[0]

    for num in nums[1:]:
        if num < 0:
            max_here, min_here = min_here, max_here

        max_here = max(num, max_here * num)
        min_here = min(num, min_here * num)
        answer = max(answer, max_here)

    return answer


print(max_product_subarray([2, 3, -2, 4]))


# 24. Smallest missing positive integer
def first_missing_positive(nums):
    n = len(nums)

    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            correct_index = nums[i] - 1
            nums[i], nums[correct_index] = nums[correct_index], nums[i]

    for i in range(n):
        if nums[i] != i + 1:
            return i + 1

    return n + 1


print(first_missing_positive([3, 4, -1, 1]))


# 25. Count subarrays whose sum equals K
def count_subarrays_sum_k(nums, k):
    prefix_counts = {0: 1}
    prefix_sum = count = 0

    for num in nums:
        prefix_sum += num
        count += prefix_counts.get(prefix_sum - k, 0)
        prefix_counts[prefix_sum] = prefix_counts.get(prefix_sum, 0) + 1

    return count


print(count_subarrays_sum_k([1, 1, 1], 2))


# 26. Longest increasing subsequence
from bisect import bisect_left

def longest_increasing_subsequence(nums):
    tails = []

    for num in nums:
        position = bisect_left(tails, num)

        if position == len(tails):
            tails.append(num)
        else:
            tails[position] = num

    return len(tails)


print(longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))


# 27. Coin Change using dynamic programming
def coin_change(coins, amount):
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0

    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], dp[value - coin] + 1)

    return dp[amount] if dp[amount] != amount + 1 else -1


print(coin_change([1, 2, 5], 11))


# 28. Word Break using dynamic programming
def word_break(text, word_list):
    words = set(word_list)
    dp = [False] * (len(text) + 1)
    dp[0] = True

    for end in range(1, len(text) + 1):
        for start in range(end):
            if dp[start] and text[start:end] in words:
                dp[end] = True
                break

    return dp[len(text)]


print(word_break("leetcode", ["leet", "code"]))


# 29. Minimum jumps to reach the last index
def minimum_jumps(nums):
    if len(nums) <= 1:
        return 0

    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])

        if i == current_end:
            if farthest == current_end:
                return -1
            jumps += 1
            current_end = farthest

            if current_end >= len(nums) - 1:
                return jumps

    return -1


print(minimum_jumps([2, 3, 1, 1, 4]))


# 30. Stock maximum profit with multiple transactions
def max_stock_profit(prices):
    profit = 0

    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]

    return profit


print(max_stock_profit([7, 1, 5, 3, 6, 4]))


# 31. LRU Cache with O(1) get() and put()
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


cache = LRUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print(cache.get(1))


# 32. Min Stack with O(1) operations
class MinStack:
    def __init__(self):
        self.stack = []
        self.minimums = []

    def push(self, value):
        self.stack.append(value)
        if not self.minimums or value <= self.minimums[-1]:
            self.minimums.append(value)

    def pop(self):
        if not self.stack:
            raise IndexError("pop from empty stack")
        value = self.stack.pop()
        if value == self.minimums[-1]:
            self.minimums.pop()
        return value

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.minimums[-1]


stack = MinStack()
stack.push(5)
stack.push(2)
print(stack.getMin())


# 33. Number of islands using DFS
def count_islands(grid):
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = set()

    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols
                or grid[r][c] != "1" or (r, c) in visited):
            return

        visited.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                dfs(r, c)
                islands += 1

    return islands


grid = [["1", "1", "0"], ["0", "1", "0"], ["1", "0", "1"]]
print(count_islands(grid))


# 34. Dijkstra's shortest path in a weighted graph
import heapq

def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        distance, node = heapq.heappop(queue)

        if distance != distances[node]:
            continue

        for neighbor, weight in graph[node]:
            new_distance = distance + weight
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                heapq.heappush(queue, (new_distance, neighbor))

    return distances


graph = {"A": [("B", 4), ("C", 1)], "B": [("D", 1)],
         "C": [("B", 2), ("D", 5)], "D": []}
print(dijkstra(graph, "A"))


# 35. Detect cycles in directed and undirected graphs
def has_directed_cycle(graph):
    state = {}  # 1 = visiting, 2 = visited

    def dfs(node):
        if state.get(node) == 1:
            return True
        if state.get(node) == 2:
            return False

        state[node] = 1
        for neighbor in graph.get(node, []):
            if dfs(neighbor):
                return True
        state[node] = 2
        return False

    return any(dfs(node) for node in graph if state.get(node) is None)


def has_undirected_cycle(graph):
    visited = set()

    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False

    return any(dfs(node, None) for node in graph if node not in visited)


directed = {0: [1], 1: [2], 2: [0]}
print(has_directed_cycle(directed))


# 36. Topological sorting (Kahn's algorithm)
from collections import deque

def topological_sort(graph):
    indegree = {node: 0 for node in graph}

    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] = indegree.get(neighbor, 0) + 1

    queue = deque(node for node in indegree if indegree[node] == 0)
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(indegree):
        raise ValueError("Graph contains a cycle")

    return order


print(topological_sort({0: [1, 2], 1: [3], 2: [3], 3: []}))


# 37. N-Queens using backtracking
def solve_n_queens(n):
    solutions = []
    board = [["."] * n for _ in range(n)]
    columns, diagonals1, diagonals2 = set(), set(), set()

    def backtrack(row):
        if row == n:
            solutions.append(["".join(line) for line in board])
            return

        for col in range(n):
            d1, d2 = row - col, row + col
            if col in columns or d1 in diagonals1 or d2 in diagonals2:
                continue

            board[row][col] = "Q"
            columns.add(col)
            diagonals1.add(d1)
            diagonals2.add(d2)

            backtrack(row + 1)

            board[row][col] = "."
            columns.remove(col)
            diagonals1.remove(d1)
            diagonals2.remove(d2)

    backtrack(0)
    return solutions


print(solve_n_queens(4))


# 38. Unique permutations of a string or array
def unique_permutations(items):
    items = sorted(items)
    used = [False] * len(items)
    current = []
    result = []

    def backtrack():
        if len(current) == len(items):
            result.append(current[:])
            return

        for i in range(len(items)):
            if used[i]:
                continue
            if i > 0 and items[i] == items[i - 1] and not used[i - 1]:
                continue

            used[i] = True
            current.append(items[i])
            backtrack()
            current.pop()
            used[i] = False

    backtrack()
    return result


print(unique_permutations("aab"))


# 39. Serialize and deserialize a binary tree
from collections import deque

class TreeNode:
    def __init__(self, value):
        self.val = value
        self.left = None
        self.right = None


def serialize(root):
    values = []

    def preorder(node):
        if node is None:
            values.append("#")
            return
        values.append(str(node.val))
        preorder(node.left)
        preorder(node.right)

    preorder(root)
    return ",".join(values)


def deserialize(data):
    values = iter(data.split(","))

    def build():
        value = next(values)
        if value == "#":
            return None
        node = TreeNode(int(value))
        node.left = build()
        node.right = build()
        return node

    return build()


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
saved = serialize(root)
print(saved)
print(serialize(deserialize(saved)))


# 40. Lowest common ancestor in a binary tree
def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root

    return left if left else right


# Example tree:     3
#                  / \
#                 5   1
#                / \
#               6   2
root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)
print(lowest_common_ancestor(root, root.left, root.right).val)
