class Node:
	def __init__(self, data, positive_child=None, negative_child=None):
		self.data = data
		self.positive_child = positive_child
		self.negative_child = negative_child


class Record:
	def __init__(self, illness, symptoms):
		self.illness = illness
		self.symptoms = symptoms
	
			
def parse_data(filepath):
	with open(filepath) as data_file:
		records = []
		for line in data_file:
			words = line.strip().split()
			records.append(Record(words[0], words[1:]))
		return records
		
		
class Diagnoser:
	def __init__(self, root: Node):
		self.root = root
		
	def diagnose(self, symptoms):
		current = self.root

		while current.positive_child is not None and current.negative_child is not None:
			if current.data in symptoms:
				current = current.positive_child
			else:
				current = current.negative_child

		return current.data
		
	def calculate_success_rate(self, records):
		success_count = 0

		if not records:
			raise ValueError("The records list is empty.")

		for record in records:
			if self.diagnose(record.symptoms) == record.illness:
				success_count += 1

		return success_count / len(records)

	def all_illnesses(self):
		from collections import Counter

		def collect_illnesses(node):
			if node is None:
				return []
			if node.positive_child is None and node.negative_child is None:
				return [node.data]  # ممكن تكون None
			return collect_illnesses(node.positive_child) + collect_illnesses(node.negative_child)

		illnesses = collect_illnesses(self.root)

		filtered_illnesses = []
		for illness in illnesses:
			if illness is not None:
				filtered_illnesses.append(illness)

		counter = Counter(filtered_illnesses)
		most_common_list = counter.most_common()

		sorted_illnesses = []
		for illness, count in most_common_list:
			sorted_illnesses.append(illness)

		return sorted_illnesses

	def paths_to_illness(self, illness):
		def find_paths(node, path, result):
			if node is None:
				return

			if node.positive_child is None and node.negative_child is None:
				if node.data == illness:
					result.append(path)
				return

			find_paths(node.positive_child, path + [True], result)

			find_paths(node.negative_child, path + [False], result)

		all_paths = []
		find_paths(self.root, [], all_paths)
		return all_paths

	def minimize(self, remove_empty=False):
		def simplify(node):

			if node.positive_child is None and node.negative_child is None:
				return node

			node.positive_child = simplify(node.positive_child)
			node.negative_child = simplify(node.negative_child)

			if (
					node.positive_child.data == node.negative_child.data and
					node.positive_child.positive_child is None and
					node.negative_child.positive_child is None
			):
				return Node(node.positive_child.data)

			if remove_empty:
				if (
						node.positive_child.data is None and
						node.positive_child.positive_child is None
				):
					return node.negative_child
				if (
						node.negative_child.data is None and
						node.negative_child.positive_child is None
				):
					return node.positive_child

			return node

		self.root = simplify(self.root)

from collections import Counter

def build_tree(records, symptoms):
	def build_node(remaining_symptoms, current_records):

		if not remaining_symptoms:

			illnesses = []
			for rec in current_records:
				illnesses.append(rec.illness)


			if not illnesses:
				return Node(None)
			most_common_illness = Counter(illnesses).most_common(1)[0][0]
			return Node(most_common_illness)

		current_symptom = remaining_symptoms[0]
		rest_symptoms = remaining_symptoms[1:]

		positive_records = []
		for rec in current_records:
			if current_symptom in rec.symptoms:
				positive_records.append(rec)

		negative_records = []
		for rec in current_records:
			if current_symptom not in rec.symptoms:
				negative_records.append(rec)

		positive_child = build_node(rest_symptoms, positive_records)
		negative_child = build_node(rest_symptoms, negative_records)

		return Node(current_symptom, positive_child, negative_child)

	root = build_node(symptoms, records)
	return Diagnoser(root)

from itertools import combinations

def optimal_tree(records, symptoms, depth):

	if depth < 0 or depth > len(symptoms):
		raise ValueError("Invalid depth value")

	for symptom in symptoms:
		if not isinstance(symptom, str):
			raise TypeError("All symptoms must be strings")

	for record in records:
		if not isinstance(record, Record):
			raise TypeError("All records must be Record objects")

	best_tree = None
	best_score = -1

	# توليد كل المجموعات الممكنة من الأعراض
	for symptom_subset in combinations(symptoms, depth):
		tree = build_tree(records, list(symptom_subset))
		score = tree.calculate_success_rate(records)

		if score > best_score:
			best_score = score
			best_tree = tree

	return best_tree



if __name__ == "__main__":
	
	# Manually build a simple tree.
	#                cough
	#          Yes /       \ No
	#        fever           healthy
	#   Yes /     \ No
	# covid-19   cold
	
	flu_leaf = Node("covid-19", None, None)
	cold_leaf = Node("cold", None, None)
	inner_vertex = Node("fever", flu_leaf, cold_leaf)
	healthy_leaf = Node("healthy", None, None)
	root = Node("cough", inner_vertex, healthy_leaf)
	
	diagnoser = Diagnoser(root)
	
	# Simple test
	diagnosis = diagnoser.diagnose(["cough"])
	if diagnosis == "cold":
		print("Test passed")
	else:
		print("Test failed. Should have printed cold, printed: ", diagnosis)

	records = [
		Record("covid-19", ["cough", "fever"]),
		Record("cold", ["cough"]),
		Record("healthy", [])
	]

	print("Success rate:", diagnoser.calculate_success_rate(records))
	print("All illnesses:", diagnoser.all_illnesses())
	print("Paths to cold:", diagnoser.paths_to_illness("cold"))