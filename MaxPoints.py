from collections import defaultdict
from math import gcd

class Solution:
    def maxPoints(self, points):
        n = len(points)
        if n <= 2:
            return n

        max_points = 0

        for i in range(n):
            slope_count = defaultdict(int)
            duplicates = 1  # include the point itself
            for j in range(i + 1, n):
                x1, y1 = points[i]
                x2, y2 = points[j]
                dx = x2 - x1
                dy = y2 - y1

                if dx == 0 and dy == 0:
                    duplicates += 1
                    continue

                g = gcd(dx, dy)
                dx //= g
                dy //= g

                # Normalize slope direction to avoid (-1, -1) vs (1, 1)
                if dx < 0:
                    dx, dy = -dx, -dy

                slope_count[(dy, dx)] += 1

            current_max = max(slope_count.values(), default=0)
            max_points = max(max_points, current_max + duplicates)

        return max_points
