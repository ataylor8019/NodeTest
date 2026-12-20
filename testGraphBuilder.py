from NodeTest import *
import random as Rand



class GraphBuilder():
    
    def __init__(self):
        self.__NodeDict = dict()
        self.__NodeJoinMapDict = dict()
        
        
    def NodeDict(self):
        return self.__NodeDict
        
    def NodeJoinMapDict(self):
        return self.__NodeJoinMapDict
        
        
        
        
        
GB = GraphBuilder()
NodeDictHandle = GB.NodeDict()
NodeJoinMapDict = GB.NodeJoinMapDict()



for i in range(10):
    NodeDictHandle[i] = Node(Rand.randint(1,1000))
    
    
    
NodeJoinMapDict[0] = [1,2]
NodeJoinMapDict[1] = [3,4]
NodeJoinMapDict[2] = [None, 6]
NodeJoinMapDict[3] = [7,None]
NodeJoinMapDict[4] = [9, None]




for key in NodeJoinMapDict.keys():
    tempList = []
    tempList.append(NodeJoinMapDict[key].pop())
    tempList.append(NodeJoinMapDict[key].pop())
    
    if (tempList[0]):
        NodeDictHandle[key].RightAdd(NodeDictHandle[tempList[0]])
        print(f"Right child of Node {key} is {tempList[0]}")
    
    if (tempList[1]): 
        NodeDictHandle[key].LeftAdd(NodeDictHandle[tempList[1]])
        print(f"Left child of Node {key} is {tempList[1]}")
    
    
    
    
testSourceNode = NodeDictHandle[0]
print(testSourceNode.Left().Value())
print(testSourceNode.Right().Value())

testSourceNodeLeftChild = testSourceNode.Left()

print(testSourceNodeLeftChild.Left().Value())

testSourceNodeLeftGrandchild = testSourceNodeLeftChild.Right()

print(testSourceNodeLeftGrandchild.Left().Value())

