# explanations for these functions are provided in requirements.py

from graph import Graph
import random

def get_diameter(graph: Graph) -> int:
	nodes = set(graph.adj_set)
	visited = dict()
	d_max = 0

	for i in range(0, 5):
		remaining_nodes = nodes - set(visited)
		if len(remaining_nodes) == 0:
			break
		r = random.choice(tuple(remaining_nodes))
		while True:
			w, ecc = graph.get_eccentricity(r, visited)
			visited[r] = ecc
			if (ecc > d_max):
				d_max = ecc
				r = w
			else:
				break

			if w in visited:
				d_max = max(d_max, visited[w])
				break
	
	return d_max


def get_clustering_coefficient(graph: Graph) -> float:

	denominator = 0
	degree_dict = dict()
	for set_node, set_tuple in graph.adj_set.items():
		degree = len(set_tuple[0])
		degree_dict[set_node] = degree
		denominator += (degree * (degree - 1)) / 2

	l_ordering = []
	l_hash = set()

	max_degree = max(degree_dict.values())
	d_array = dict()
	for i in range(1, max_degree + 1):
		d_array[i] = []
	for node, degree in degree_dict.items():
		d_array[degree].append(node)
	
	neighbor_dict = dict()
	for node in degree_dict.keys():
		neighbor_dict[node] = []

	k = 0
	n = len(degree_dict)
	for _ in range(0, n - 1):
		i = 0
		for degree in d_array:
			if len(d_array[degree]) != 0:
				i = degree
				break
		if i == 0:
			break
		k = max(k, i)
		curr_node = d_array[i][0]
		l_ordering.insert(0, curr_node)
		l_hash.add(curr_node)
		d_array[i].remove(curr_node)

		neighbors_set = graph.adj_set[curr_node][0]
		for w in neighbors_set:
			if w not in l_hash:
				d_array[degree_dict[w]].remove(w)
				degree_dict[w] -= 1
				if degree_dict[w] == 0:
					l_ordering.insert(0, w)
				else:
					d_array[degree_dict[w]].append(w)
				neighbor_dict[curr_node].append(w)

	triangle_count = 0
	for v in l_ordering:
		neighbors_list = neighbor_dict[v]
		list_len = len(neighbors_list)
		for i in range(0, list_len - 1):
			for j in range(i + 1, list_len):
				v1 = neighbors_list[i]
				v2 = neighbors_list[j]
				if v1 in graph.adj_set[v2][0]:
					triangle_count += 1

	numerator = 3 * triangle_count
	clustering_coef = float(numerator) / float(denominator)
	return clustering_coef


def get_degree_distribution(graph: Graph) -> dict[int, int]:
	degree_dict = dict()

	for set_node, set_tuple in graph.adj_set.items():
		set_neighbors = set_tuple[0]
		degree = len(set_neighbors)
		if degree not in degree_dict:
			degree_dict[degree] = 1
		else:
			degree_dict[degree] += 1
	
	return degree_dict

