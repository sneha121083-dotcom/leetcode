class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        n = len(isConnected)
        visited = set()
        provinces = 0

        for city in range(n):
            if city not in visited:
                provinces += 1
                stack = [city]
                visited.add(city)

                while stack:
                    curr = stack.pop()
                    for neighbor in range(n):
                        if isConnected[curr][neighbor] == 1 and neighbor not in visited:
                            visited.add(neighbor)
                            stack.append(neighbor)

        return provinces
