class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # st = [(i, j) for i,j in zip(position, speed)]

        # print(st)
        # st.sort(reverse=True)

        # i = 0
        # fleet = 0
        # while i < len(st)-1:
        #     if st[i][1] < st[i+1][1]:
        #         fleet += 1
        #     i += 1

        #print(fleet)
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)

        fleets = 1
        prevTime = (target - pair[0][0]) / pair[0][1]
        for i in range(1, len(pair)):
            currCar = pair[i]
            currTime = (target - currCar[0]) / currCar[1]
            if currTime > prevTime:
                fleets += 1
                prevTime = currTime
        return fleets



