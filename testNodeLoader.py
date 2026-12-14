# testNodeLoader.py - will eventually be used to create nodes to fill Binary trees for various tests and demonstrations.

# Current process logic (2026-12-14):
# Get number of desired nodes to create.
# Create desired nodes with random values.
# Loop through created nodes, report back their values.


import random as Rand
from NodeTest import *


nodeCount = 100
nodeValue = 0
nodeStack = []

for nodeNum in range(nodeCount):
    nodeValue = Rand.randint(1,1000)
    node = Node(nodeValue)
    nodeStack.append(node)
    
currentNodeCount = 1
for node in nodeStack:
    print(f"Value of Node {currentNodeCount} is {node.Value()}")
    currentNodeCount+=1