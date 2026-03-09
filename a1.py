class cleasy:
    __pvar="private variable"
    def __pfunc(self):
        return "This is a private function"
    def fun1(self):
        return "This is a public function"
ob1=cleasy()
print(ob1.fun1())
print(ob1.__pfunc())