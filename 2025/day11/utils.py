
def parse_data(input):
    graph = {}
    for line in input:
        node, *neighbors = line.strip().split(' ')
        node = node.rstrip(':')
        graph[node] = neighbors

    return graph