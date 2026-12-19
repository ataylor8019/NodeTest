import random as Rand

class RowQueue():
    
    def __init__(self):
        self.__rowNodeDict = dict()
        self.__rowMapDict = dict()
        
    # def __setattr__(self, name, value):    
    
    # def RowNum(self, rowNum):
        # return self.__rowQueue[rowNum]
        
    def NodeDict(self):
        return self.__rowNodeDict

    def MapDict(self):
        return self.__rowMapDict        

RQ = RowQueue()
NDShortcut = RQ.NodeDict()


NDShortcut[0] = 1
NDShortcut[1] = 1
NDShortcut[3] = None

print(NDShortcut)
print(NDShortcut.keys())


MDShortcut = RQ.MapDict()

for key in NDShortcut:
    R_ = Rand.randint(0,1)
    L_ = Rand.randint(0,1)
    
    MDShortcut[key] = [R_, L_]
    
    
print(MDShortcut)