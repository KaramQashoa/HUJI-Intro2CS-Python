class Tree:
    def __init__(self, value, branches=[]):
        self.value = value
        self.branches = list(branches)

def bfs_order(tree):
    if tree is None:
        return

    queue = [tree]

    while len(queue) > 0:
        current_node = queue.pop(0)

        yield current_node.value

        for branch in current_node.branches:
            queue.append(branch)

