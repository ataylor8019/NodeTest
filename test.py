from NodeTest import *


#test LeftAdd method of Node object
def testLeftAdd_1():
    try:
        rootNode = Node(1)
        success = rootNode.LeftAdd(2)
        assert success, "Method failed to add node"
        print("Succeeded")
    except AssertionError as AsE_:
        print(f"Method failed to add node. Specific error message is {str(AsE_)}")
        
def testLeftAdd_2():
    try:
        rootNode = Node(1)
        success = rootNode.LeftAdd(2)
        success = rootNode.LeftAdd(3)
        assert success, "Method failed to add node"
        print("Succeeded")
    except AssertionError as AsE_:
        print(f"Method failed to add node. Specific error message is {str(AsE_)}")
        
        
#test RightAdd method of Node object
def testRightAdd_1():
    try:
        rootNode = Node(1)
        success = rootNode.RightAdd(2)
        assert success, "Method failed to add node"
        print("Succeeded")
    except AssertionError as AsE_:
        print(f"Method failed to add node. Specific error message is {str(AsE_)}")
def testRightAdd_2():
    try:
        rootNode = Node(1)
        success = rootNode.RightAdd(2)
        success = rootNode.RightAdd(3)
        assert success, "Method failed to add node"
        print("Succeeded")
    except AssertionError as AsE_:
        print(f"Method failed to add node. Specific error message is {str(AsE_)}")
    
#test Left method of Node object
def testLeft_1():
    try:
        rootNode = Node(1)
        success = rootNode.LeftAdd(2)
        assert rootNode.Left() is not None
        print("Succeeded")
    except AssertionError as AsE_:
        
        print(f"Left node value is None. Specific error message is {str(AsE_)}")
        
        
def testLeft_2():
    try:
        rootNode = Node(1)
        assert rootNode.Left() is not None
        print("Succeeded")
    except AssertionError as AsE_:
        
        print(f"Left node value is None. Specific error message is {str(AsE_)}")
        
        
        
                
#test Right method of Node object
def testRight_1():
    try:
        rootNode = Node(1)
        success = rootNode.RightAdd(2)
        assert rootNode.Right() is not None
        print("Succeeded")
    except AssertionError as AsE_:
        
        print(f"Right node value is None. Specific error message is {str(AsE_)}")
    
def testRight_2():
    try:
        rootNode = Node(1)
        assert rootNode.Right() is not None
        print("Succeeded")
    except AssertionError as AsE_:
        
        print(f"Right node value is None. Specific error message is {str(AsE_)}")

#test addition of node object directly to attribute
def testNodeAdd_1():
    try:
        rootNode = Node(1)
        subNode = Node(3)
        success = rootNode.LeftAdd(2)
        rootNode.Left = subNode
        success = rootNode.Left.Value() == 3
        assert success, "Method failed to add node"
        print("Succeeded")
    except AssertionError as AsE_:
        print(f"Method failed to add node using equals sign. Specific error message is {str(AsE_)}")
        
        
def testNodeAdd_2():
    try:
        rootNode = Node(1)
        subNode = 3
        rootNode.Left = subNode
        success = isinstance(rootNode.Left(), Node)
        print("Success is ", success)
        assert success, "Method failed to add node"
        print("Succeeded")
    except AssertionError as AsE_:
        print(f"Method failed to add node using equals sign. Specific error message is {str(AsE_)}")
    except AttributeError as AtE_:
        print(f"Object does not have attribute called or queried. Specific error message is {str(AtE_)}")
        
testLeftAdd_1()
testRightAdd_1()

testLeftAdd_2()
testRightAdd_2()

testNodeAdd_1()
testNodeAdd_2()