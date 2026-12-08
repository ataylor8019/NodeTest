import NodeTest.nodeTest as NT


try:
    rootNode = NT.Node(100)
    print(rootNode.Value())
    rootNode.LeftAdd(10)
    rootNode.LeftAdd(15)
    rootNode.LeftAdd(20)
    print(str(rootNode.Left().Value()))
except ValueError as VE_:
    print(f"Node currently has no value. Specific error message is {str(VE_)}")
except AttributeError as AE_:
    print(f"Problem with Node attribute. Specific error message is {str(AE_)}")