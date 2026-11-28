from collections import deque
from itertools import count
import heapq


# Граф задается словарем списков смежности, включая изолированные вершины.
# В задачах 1, 2 и 4 граф простой и неориентированный.
# Каждое ребро хранится в списках обоих концов, None не является вершиной.
# V - число вершин, E - число ребер. Оценки для словарей и множеств ожидаемые.


# 1. Поиск цикла в графе.
# BFS запоминает родителя каждой вершины при ее добавлении в очередь.
# Обратный переход к родителю не образует цикл, но ребро к любой другой
# уже обнаруженной вершине замыкает путь в дереве обхода и создает цикл.
# Запускаем BFS из каждой еще не посещенной вершины для всех компонент.
# Время O(V+E), дополнительная память O(V).
def has_cycle(graph):
    parent = {}

    for start in graph:
        if start in parent:
            continue

        parent[start] = None
        queue = deque([start])

        while queue:
            v = queue.popleft()

            for neighbor in graph[v]:
                if neighbor == parent[v]:
                    continue

                if neighbor in parent:
                    return True

                parent[neighbor] = v
                queue.append(neighbor)

    return False


# 2. Проверка, является ли граф деревом.
# Связный неориентированный граф с V вершинами является деревом тогда
# и только тогда, когда содержит ровно V-1 ребро. Считаем каждое ребро
# один раз, деля сумму длин списков смежности на 2.
# BFS проверяет связность: из одной вершины должны быть достижимы все.
# Время O(V+E), дополнительная память O(V).
def is_tree(graph):
    if not graph:
        return False

    n = len(graph)
    if sum(len(neighbors) for neighbors in graph.values()) != 2 * (n - 1):
        return False

    start = next(iter(graph))
    visited = {start}
    queue = deque([start])

    while queue:
        v = queue.popleft()

        for neighbor in graph[v]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return len(visited) == n


# 3. Алгоритм Дейкстры.
# Взвешенный граф задается словарем словарей: graph[v][u] - вес ребра.
# Веса неотрицательны, стартовая вершина присутствует в графе.
# Min-heap позволяет выбирать вершину с минимальной оценкой расстояния.
# При неотрицательных весах ее актуальная оценка уже окончательна.
# Релаксация ребра улучшает расстояние, если путь через v короче известного.
# При улучшении добавляем новую запись в кучу, старую позднее пропускаем.
# Счетчик нужен для разрешения равных приоритетов без сравнения вершин.
# Успешных релаксаций O(E), размер кучи O(E+1).
# Время O(V+E*log(E+1)), для простого графа O((V+E)*log(V)) при V >= 2.
# Дополнительная память O(V+E), включая кучу и словари.
# Возвращаем расстояния и предков для восстановления кратчайших путей.
def dijkstra(graph, start):
    dist = {v: float('inf') for v in graph}
    parent = {start: None}
    dist[start] = 0

    order = count()
    heap = [(0, next(order), start)]

    while heap:
        current_dist, _, v = heapq.heappop(heap)

        if current_dist > dist[v]:
            continue

        for neighbor, weight in graph[v].items():
            new_dist = current_dist + weight

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                parent[neighbor] = v
                heapq.heappush(heap, (new_dist, next(order), neighbor))

    return dist, parent


# Предки задают путь от конечной вершины к стартовой.
# Для недостижимой вершины возвращаем None.
# Время O(V), память O(V) на результат.
def restore_path(parent, target):
    if target not in parent:
        return None

    path = []
    while target is not None:
        path.append(target)
        target = parent[target]

    return path[::-1]


# 4. Проверка двудольности.
# BFS красит каждую вершину в цвет, противоположный цвету ее соседа.
# Если два соседа уже имеют одинаковый цвет, требования противоречивы.
# Если конфликтов нет, вершины двух цветов образуют две доли графа.
# Проверяем все компоненты, в том числе изолированные вершины.
# Время O(V+E), дополнительная память O(V).
def is_bipartite(graph):
    colors = {}

    for start in graph:
        if start in colors:
            continue

        colors[start] = 1
        queue = deque([start])

        while queue:
            v = queue.popleft()

            for neighbor in graph[v]:
                if neighbor not in colors:
                    colors[neighbor] = -colors[v]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[v]:
                    return False

    return True
