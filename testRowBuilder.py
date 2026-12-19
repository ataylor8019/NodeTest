from NodeTest import *
import random as Rand

class RowQueue():
    
    def __init__(self):
        # holds list of objects for each row.
        self.__rowNodeDict = dict()
        
        # holds list corresponding to which leaves of object in a given row should be attached to objects in the following row.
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


NDShortcut[0] = [Node(1),]
NDShortcut[1] = [Node(2),None]
NDShortcut[2] = [Node(4), Node(5), None, None]



print(NDShortcut)
print(NDShortcut.keys())


MDShortcut = RQ.MapDict()

MDShortcut[0] = [[1,0]]
MDShortcut[1] = [[1,1],[0,0]]
MDShortcut[2] = []


# Add segment where ND and MD shortcuts are added, map for MD is made based on whether individual Node is a Node or None. Will pop entries from NDShortcut temp list into smaller lists by 2, create map list for MDShortcut.
for Nkey, Mkey in zip(NDShortcut.keys(), MDShortcut.keys()):
    # tempNodeSource = (NDShortcut[Nkey+1])[:] if (Nkey + 1) in NDShortcut.keys() else None
    # print(tempNodeSource)
    rowNodeAddStepNumber = 0
    for Nitem, Mitem in zip(NDShortcut[Nkey], MDShortcut[Mkey]):
        
        if Mitem[0] == 1: 
            Nitem.LeftAdd((NDShortcut[Nkey+1])[rowNodeAddStepNumber])
            # print(Nitem.Left().Value())
            print(1)
        else:
            print(0)
            
        if Mitem[1] == 1:
            Nitem.RightAdd((NDShortcut[Nkey+1])[rowNodeAddStepNumber])
            # print(Nitem.Right().Value())
            print(1)
        else:
            print(0)
        
        rowNodeAddStepNumber+=1
    
    
# for key in NDShortcut:
    # MDShortcut[key] = []
    # for item in NDShortcut[key]:
        # R_ = Rand.randint(0,1)
        # L_ = Rand.randint(0,1)
    
        # MDShortcut[key].append([R_, L_])
    
    
# print(MDShortcut)

# print((NDShortcut[0])[0].Value())

testNodeResult = (NDShortcut[0])[0]

print(testNodeResult.Value())

# testNodeResult.LeftAdd((NDShortcut[1])[0])

# print((NDShortcut[1])[0].Value())

# testDummyNode = Node(6)
# testNodeResult.LeftAdd(testDummyNode)


leftTestNodeResult = testNodeResult.Left()
# print(leftTestNodeResult)
print(leftTestNodeResult.Value())