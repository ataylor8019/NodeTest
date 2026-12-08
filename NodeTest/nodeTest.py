class Node():
    def __init__(self, value_=None):
        self.__value=value_
        self.__Left=None
        self.__Right=None
        
        
    def Right(self):
        return self.__Right
        
    def Left(self):
        return self.__Left
        
    def RightAdd(self, value_):
        if self.__Right is None:
            self.__Right=Node(value_)
            return True
        else:
            raise AttributeError(f"Node Leaf Right currently exists, cannot overwrite. Failed trying to insert value {str(value_)}")
            
            
    def LeftAdd(self, value_):
        if self.__Left is None:
            self.__Left=Node(value_)
            return True
        else:
            raise AttributeError(f"Node Leaf Left currently exists, cannot overwrite. Failed trying to insert value {str(value_)}")
            
            
    def Value(self):
        if self.__value:
            return self.__value
        raise ValueError("Node has no value")