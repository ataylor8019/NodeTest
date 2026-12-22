class Node():
    def __init__(self, value_=None):
        self.__value=value_
        self.__Left=None
        self.__Right=None
        # self.Left = None
        # self.Right = None
        
    
    # def __setattr__(self, name, value):
        # if name == "Left" and isinstance(value, Node):
            # super().__setattr__(name, value)
            # self.__Left = self.Left
            # return
        # if name == "Right" and isinstance(value, Node):
            # super().__setattr__(name, value)
            # self.__Right = self.Right
            # return
        # if name != "Left" and name != "Right":
            # super().__setattr__(name, value)
    
    def __isNotNode(self, value_):
        if isinstance(value_, int):
            return True
            
        if isinstance(value_, float):
            return True
    
        if isinstance(value_, complex):
            return True

        if isinstance(value_, list):
            return True

        if isinstance(value_, tuple):
            return True

        if isinstance(value_, range):
            return True

        if isinstance(value_, dict):
            return True

        if isinstance(value_, set):
            return True

        if isinstance(value_, frozenset):
            return True

        if isinstance(value_, bool):
            return True

        if isinstance(value_, bytes):
            return True

        if isinstance(value_, bytearray):
            return True

        if isinstance(value_, memoryview):
            return True            
        
        if isinstance(value_, Node):
            return False
            
        return False
            
    def Right(self):
        return self.__Right
        
    def Left(self):
        return self.__Left
        
    def RightAdd(self, value_):
        makeNode = self.__isNotNode(value_)
        if makeNode: 
            self.__Right=Node(value_)
        else:
            self.__Right=value_
        # if self.__Right is None:
            # self.__Right=Node(value_)
            # return True
        # return False
            
            
    def LeftAdd(self, value_):
        makeNode = self.__isNotNode(value_)
        if makeNode: 
            self.__Left=Node(value_)
        else:
            self.__Left=value_
        # if self.__Left is None:
            # self.__Left=Node(value_)
            # return True
        # return False
            
            
    def Value(self):
        if self.__value:
            return self.__value
        raise ValueError("Node has no value")