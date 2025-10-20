class Vertex:
	def __init__(self, key):
		self.key = key
		self.adjacent = set()

	def add_edge(self, vertex):
		self.adjacent.add(vertex)

	def get_edges(self):
		return self.adjacent

class Graph:
	def __init__(self):
		self.graph = {}
		self.n_vertices = 0

	def add_vertex(self, key):
		if key not in self.graph:
			self.graph[key] = Vertex(key)
			self.n_vertices += 1

	def add_edge(self, from_key, to_key):
		if from_key not in self.graph:
			self.add_vertex(from_key)
		if to_key not in self.graph:
			self.add_vertex(to_key)
		self.graph[from_key].add_edge(self.graph[to_key])

	def get_vertices(self):
		return self.graph.values()
	
	def dfs(self, start_key):
		visited = set()
		result = []

		def dfs_helper(vertex):
			visited.add(vertex.key)
			result.append(vertex.key)
			for neighbor in vertex.get_edges():
				if neighbor.key not in visited:
					dfs_helper(neighbor)

		if start_key in self.graph:
			dfs_helper(self.graph[start_key])
		return result

if __name__ == "__main__":
	g = Graph()
	g.add_edge(1, 2)
	g.add_edge(1, 3)
	g.add_edge(2, 4)
	g.add_edge(3, 4)
	g.add_edge(4, 5)

	print("DFS starting from vertex 1:", g.dfs(1))