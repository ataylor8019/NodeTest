from NodeTest import *
import random as Rand



# Class creates two dictionaries, one to hold the created nodes, one to hold lists that contain the numbers of the nodes that are the leaves of the corresponding nodes in the first dictionary.
class GraphBuilder():
    
    def __init__(self):
        self.__NodeDict = dict()
        self.__NodeJoinMapDict = dict()
        
        
    def NodeDict(self):
        return self.__NodeDict
        
    def NodeJoinMapDict(self):
        return self.__NodeJoinMapDict
        
        
        
        
        
GB = GraphBuilder()

#This is so we don't have to keep calling ugly looking method to access dictionaries.
NodeDictHandle = GB.NodeDict()
NodeJoinMapDict = GB.NodeJoinMapDict()



# This makes us 10 Node objects with random values, stuffs them in our Node dictinary.
for i in range(10):
    NodeDictHandle[i] = Node(Rand.randint(1,1000))
    
    



#This is defining what nodes connect to what leaves of a given node.
# Example: NodeJoinMapDict[0] = [1,2] adds this to the dictionary: "0: [1,2]"    
# Further logic will look at the key for this dictionary, assign NodeJoinMapDict[key] to a temp list. Same logic will look at the same key for NodeDictHandle, assign NodeDictHandle[tempList[0]] to the Left node, and NodeDictHandle[tempList[1]] to the Right Node.
NodeJoinMapDict[0] = [1,2]
NodeJoinMapDict[1] = [3,4]
NodeJoinMapDict[2] = [None, 6]
NodeJoinMapDict[3] = [7,None]
NodeJoinMapDict[4] = [9, None]




# The further logic:
# Make a new temp list, assign the list returned by current NodeJoinMapDict[key] to temp list.
for key in NodeJoinMapDict.keys():
    tempList = NodeJoinMapDict[key]

    if (tempList[0]):
        NodeDictHandle[key].LeftAdd(NodeDictHandle[tempList[0]])
        print(f"Left child of Node {key} is {tempList[0]}")
    
    if (tempList[1]): 
        NodeDictHandle[key].RightAdd(NodeDictHandle[tempList[1]])
        print(f"Right child of Node {key} is {tempList[1]}")
    
    
    

#This tests if the tree built actually works.
#Tree should look like this:


#                0
#             /    \
#            1      2
#           / \     / \
#         3     4       6
#       /      /
#      7      9

#All of the below should work: Left of Node 0 is Node 1,Right of Node 1 is Node 4, and Left of Node 4 is Node 9
testSourceNode = NodeDictHandle[0]
print(testSourceNode.Left().Value())
print(testSourceNode.Right().Value())

testSourceNodeLeftChild = testSourceNode.Left()

print(testSourceNodeLeftChild.Left().Value())

testSourceNodeLeftGrandchild = testSourceNodeLeftChild.Right()

print(testSourceNodeLeftGrandchild.Left().Value())

