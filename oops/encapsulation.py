#encapsulation:
'''combine multiple units into single unit is known it as a encapsulation.
there r 3 types
1)public data
2)protective data(_)
3)private data(__)'''

#public data
'''class parent():
    publicdata=10
    def publicmethod1(self):
        print(self.publicdata)
class child(parent):
    def publicmethod2(self):
        print(self.publicdata)
obj1=parent()
obj2=child()
obj1.publicmethod1()
obj2.publicmethod2()'''

#_protective data
'''class parent():
    _protecteddata=100 #if u give string or number
    def method1(self):
        print(self._protecteddata)
class child(parent):
    def method2(self):
        print(self._protecteddata)
obj1=parent()
obj2=child()
obj1.method1()
obj2.method2()
print(obj1._protecteddata)
print(obj2._protecteddata)'''

#__private data
'''class parent():
    __privatedata="suvarna"
    def method1(self):
        print(self.__privatedata)
class child(parent):
    def method2(self):
        print(self._parent__privatedata)
obj1=parent()
obj2=child()
obj1.method1()
obj2.method2()'''










