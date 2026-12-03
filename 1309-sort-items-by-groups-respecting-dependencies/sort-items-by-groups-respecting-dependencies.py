from collections import defaultdict, deque
from typing import List


class Solution:

  def sortItems(
      self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
  ) -> List[int]:
    # 1. Assign a unique new group ID to every item with group == -1 [00:01:47]
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1

    # 2. Build separate graphs and indegree arrays for items and groups [00:01:35]
    item_graph = defaultdict(list)
    item_indegree = [0] * n

    group_graph = defaultdict(list)
    group_indegree = [0] * group_id

    for curr in range(n):
      for prev in beforeItems[curr]:
        # Item-level dependency [00:02:13]
        item_graph[prev].append(curr)
        item_indegree[curr] += 1

        # Group-level dependency (only if items are in different groups) [00:02:13]
        if group[prev] != group[curr]:
          group_graph[group[prev]].append(group[curr])
          group_indegree[group[curr]] += 1

    # 3. Standard BFS Topological Sort helper (Kahn's Algorithm) [00:02:19]
    def topological_sort(graph, indegree, total_nodes):
      queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
      sorted_order = []

      while queue:
        curr = queue.popleft()
        sorted_order.append(curr)
        for nxt in graph[curr]:
          indegree[nxt] -= 1
          if indegree[nxt] == 0:
            queue.append(nxt)

      # Return empty list if a cycle is detected [00:03:35]
      return sorted_order if len(sorted_order) == total_nodes else []

    # 4. Run topological sort on both levels [00:02:32]
    sorted_items = topological_sort(item_graph, item_indegree, n)
    sorted_groups = topological_sort(group_graph, group_indegree, group_id)

    if not sorted_items or not sorted_groups:
      return []

    # 5. Bundle sorted items into their respective groups [00:02:32]
    ordered_groups = defaultdict(list)
    for item in sorted_items:
      ordered_groups[group[item]].append(item)

    # 6. Combine items according to the sorted group order [00:02:39]
    result = []
    for grp in sorted_groups:
      result.extend(ordered_groups[grp])

    return result