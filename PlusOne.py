class p:
    def plusOne(self,list):

        result = int("".join(map(str,list)))
        result +=1
        print(result)

    def thirdLargest(self,list):
        max = 0
        second = 0
        third = 0
        for x in range(len(list)):
            if max < list[x]:
                third = max
                second = max
                max = list[x]



        #list.remove(max)
        #max = 0
        #for x in range(len(list)):
        #    if max < list[x]:
        #        max = list[x]
        print(second)


p = p()
l1 = [1,2,3]
p.thirdLargest(l1)