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
        return False
            
            
    def LeftAdd(self, value_):
        if self.__Left is None:
            self.__Left=Node(value_)
            return True
        return False
            
            
    def Value(self):
        if self.__value:
            return self.__value
        raise ValueError("Node has no value")