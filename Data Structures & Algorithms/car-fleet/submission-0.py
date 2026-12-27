class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        car_positions = [(position[i], speed[i]) for i in range(len(position))]
        car_positions.sort(reverse=True)

        stack = [] # holds position, speed, time
        for position, speed in car_positions:
            time = (target-position) / speed
            if not stack or time > stack[-1][2]:
                stack.append([position, speed, time])
        print(stack)

        return len(stack)
