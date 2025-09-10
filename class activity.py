class Rect:
    def __init__(self):
        self.length=0.0
        self.breadth=0.0
    def setLength(self,len):
        self.length=len
    def getLength(self):
        return self.length
    def setBreadth(self,brd):
        self.breadth=brd
    def getBreadth(self):
        return self.breadth
    def areaCalculation(self):
        return self.length*self.breadth

rec=Rectangle()
rec.setLength(20)
rec.setBreadth(25.2)
print("The length of the rectangle is: ",rec.getLength())
print("The breath of the rectangle is: ",rec.getBreadth())
print("The area of the rectangle is: ",round(rec.areaCalculation(),2))

