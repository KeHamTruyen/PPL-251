#!/usr/bin/env python3
import sys
sys.path.insert(0, 'tests')
from utils import Checker

source = """
class A {}
class votien{
    A a := nil;
    static void main(){
        A& b := this.a;
        A& c := b;
    }
}
"""

result = Checker(source).check_from_source()
print(f"Result: {result}")
expected = "Static checking passed"
print(f"Expected: {expected}")
print(f"Match: {result == expected}")
