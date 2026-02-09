class S:
    def leader(self,l1,l2):

        for x in range(len(l1)):
            count = 0
            for y in range(x+1, len(l1)):
                if l1[x]>=l1[y]:
                    count+=1

            if count == len(l1)-x -1:
                l2.append(l1[x])
        l3 = set(l2)
        return list(l3)

s =  S()
l1 = [10, 9, 9, 9]

l2 = []

print(s.leader(l1,l2))
