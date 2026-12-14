class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse = True)

        count = 0
        slow_time = 0.0

        for pos, spd in cars:
            time = (target - pos) / spd
            if time > slow_time:
                count += 1
                slow_time = time
        return count