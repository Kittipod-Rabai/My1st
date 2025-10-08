class BubbleSorter:

    def __init__(self,unsort):
        self.unsort = unsort

    def display(self):
        return self.unsort

    def sort(self):
        unsort = self.unsort
        print("Current data:", unsort)
        for i in range(len(unsort)):
            for j in range(len(unsort), i+1, -1):
                if unsort[j-1] < unsort[j-2]:
                    tmp = unsort[j-2]
                    tmp2 = unsort[j-1]
                    unsort[j-1] = tmp
                    unsort[j-2] = tmp2
                print("After round:",i,unsort)
            self.unsort = unsort


num = [64,34,25,17,22,11]
sorter = BubbleSorter(num)

sorter.display()
sorter.sort()
sorter.display()

