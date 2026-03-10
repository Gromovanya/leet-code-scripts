import time


class Graph:
    def __init__(self):
        self.nodes = {}

    def add_edge(self, node1, node2, weight):
        if node1 not in self.nodes.keys():
            self.nodes[node1] = [(node2, weight)]
        else:
            self.nodes[node1].append((node2, weight))
        if node2 not in self.nodes.keys():
            self.nodes[node2] = [(node1, weight)]
        else:
            self.nodes[node2].append((node1, weight))

    def dijkstra(self, start):
        if start not in self.nodes.keys():
            raise ValueError("Not node in dict nodes")

        distances = {key: float("inf") for key in self.nodes.keys()}
        distances[start] = 0
        unvisited = set(self.nodes.keys())

        while unvisited:
            cur_mark = min(unvisited, key=lambda node: distances[node])

            for neighbor, weight in self.nodes[cur_mark]:
                if neighbor in unvisited:
                    new_distance = distances[cur_mark] + weight
                    if new_distance < distances[neighbor]:
                        distances[neighbor] = new_distance
            unvisited.remove(cur_mark)
        return distances

    def bellman_ford(self, start):
        if start not in self.nodes.keys():
            raise ValueError("Not node in dict nodes")

        distances = {key: float("inf") for key in self.nodes.keys()}
        distances[start] = 0

        for node1, rib in self.nodes.items():
            for node2, weight in rib:
                print(node2, weight)

        return distances

if __name__ == '__main__':
    start_time = time.time()

    graph = Graph()
    graph.add_edge('A', 'B', 1)
    graph.add_edge('A', 'C', 4)
    graph.add_edge('B', 'C', 2)
    graph.add_edge('B', 'D', 5)
    graph.add_edge('C', 'D', 1)

    print(f"Вершины графа - {graph.nodes}")
    # print(f"Алгоритм Дейкстры - {graph.dijkstra('A')}")
    print(f"Алгоритм Беллмана-Форда - {graph.bellman_ford('A')}")
    # print(f"Алгоритм Прима{graph.prim()}")

    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
