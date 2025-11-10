import unittest

def abs_max(a:int,b:int) ->int:
    if abs(a)>abs(b):
        return abs(a) 
    elif abs(a)abs(b):
        return abs(b)
    else:
        return"Egyenlő"
    
class hasonlít(unittest.TestCase):
    def test_two_positive(self):
        fgv=abs_max(1,4)
        print(fgv)
    def test_one_positive(self):
        fgv=abs_max(1,-5)
        print(fgv)
    def test_two_negative(self):
        fgv=abs_max(-9,-3)
        print(fgv)
unittest.main()