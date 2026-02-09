class A:
    def missingpositive(self, L1):
        # Filter only positive numbers
        positives = [x for x in L1 if x > 0]

        # Convert to set for faster lookup
        pos_set = set(positives)

        # Start checking from 1 upwards
        i = 1
        while True:
            if i not in pos_set:
                return i
            i += 1

# Example test
L1 = [-8, 0, -1, -4, -3]
obj = A()
a = obj.missingpositive(L1)
print(a)  # Output: 1
