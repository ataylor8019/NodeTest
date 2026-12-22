from NodeTest import *

testNode_1 = Node(1)
testNode_1.LeftAdd(3)

print(testNode_1.Left().Value())

testNode_2 = Node(6)
testNode_3 = Node(12)
testNode_2.LeftAdd(testNode_3)

print(testNode_2.Left().Value())
