# explanations for member functions are provided in requirements.py
# each file that uses a graph should import it from this file.

from collections.abc import Iterable

class Graph:
	def __init__(self, num_nodes: int, edges: Iterable[tuple[int, int]]):
		self.num_nodes = num_nodes
		self.edges = edges
		# Adjacency Set => Node: (set of neighbors, set of edges)
		self.adj_set = dict()
		for node_pair in edges:
			if node_pair[0] not in self.adj_set:
				self.adj_set[node_pair[0]] = (set(), set())
			if node_pair[1] not in self.adj_set:
				self.adj_set[node_pair[1]] = (set(), set())

			self.adj_set[node_pair[0]][0].add(node_pair[1])
			self.adj_set[node_pair[1]][0].add(node_pair[0])
			self.adj_set[node_pair[0]][1].add(node_pair)
			self.adj_set[node_pair[1]][1].add(node_pair)

	def get_num_nodes(self) -> int:
		return self.num_nodes

	def get_num_edges(self) -> int:
		return len(self.edges)

	def get_neighbors(self, node: int) -> Iterable[int]:
		
		for set_node, set_tuple in self.adj_set.items():
			if set_node == node:
				set_neighbors = set_tuple[0]
				for neighbor in set_neighbors:
					yield neighbor
				break

	def get_eccentricity(self, node: int, visited_dict: dict) -> tuple[int, int]:
		if (self.num_nodes <= 1):
			return node, 0

		visited_set = set()
		visited_set.add(node)
		queue = []
		queue.append(node)
		d_max = 0
		farthest_node = node
		while len(queue) > 0:
			next_level = []
			for q_node in queue:
				visited_set.add(q_node)
				neighbors = self.adj_set[q_node][0]
				for neighbor in neighbors:
					if neighbor not in visited_set:
						visited_set.add(neighbor)
						next_level.append(neighbor)
			
			if len(next_level) == 0:
				found = False
				for q_node in queue:
					if q_node not in visited_dict:
						found = True
						farthest_node = q_node
						break
				if not found:
					farthest_node = queue[0]
			else:
				d_max += 1

			queue = next_level

		return farthest_node, d_max


	# feel free to define new methods in addition to the above
	# fill in the definitions of each required member function (above),
	# and for any additional member functions you define
