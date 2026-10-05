from fn_math import fn_math
from fn_datetime import fn_datetime
from fn_random import fn_random
from fn_json import fn_json
from fn_os import fn_os

from fn_requests import fn_requests
from fn_numpy import fn_numpy
from fn_pandas import fn_pandas
from fn_pillow import fn_pillow
from fn_colorama import fn_colorama
from fn_bs4 import fn_bs4
from fn_pydantic import fn_pydantic
from fn_sympy import fn_sympy
from fn_tabulate import fn_tabulate
from fn_art import fn_art

def main():
    print("1. math:", fn_math([4, 9, 16]))
    print("2. datetime:", fn_datetime(["%Y-%m-%d"]))
    print("3. random:", fn_random(3))
    print("4. json:", fn_json({"lab": 4}))
    print("5. os:", fn_os("."))
    
    print("6. requests:", fn_requests(["https://httpbin.org/status/200"]))
    print("7. numpy:", fn_numpy([10, 20, 30]))
    print("8. pandas:\n", fn_pandas({"A": [1, 2], "B": [3, 4]}))
    print("9. pillow:", fn_pillow((50, 50)))
    print("10. colorama:", fn_colorama("Зелений текст"))
    print("11. bs4:", fn_bs4("<h1>Hello</h1>"))
    print("12. pydantic:", fn_pydantic({"id": 1}))
    print("13. sympy:", fn_sympy("x**2 + 1"))
    print("14. tabulate:\n", fn_tabulate([["A", 1], ["B", 2]]))
    print("15. art:\n", fn_art("LAB 4"))

if __name__ == "__main__":
    main()