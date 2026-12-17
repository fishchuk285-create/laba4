from fn_math import calculate_hypotenuse
from fn_datetime import get_current_time_formatted
from fn_random import generate_random_passcode
from fn_json import convert_dict_to_json_str
from fn_os import get_current_directory_files
from fn_requests import check_website_status
from fn_numpy import calculate_array_mean
from fn_pandas import create_summary_dataframe
from fn_pillow import create_blank_image
from fn_colorama import print_colored_message
from fn_bs4 import extract_title_from_html
from fn_pydantic import validate_user_data
from fn_sympy import solve_simple_equation
from fn_tabulate import format_data_table
from fn_art import generate_ascii_art


def main():
    print("1. math:", calculate_hypotenuse(3, 4))
    print("2. datetime:", get_current_time_formatted())
    print("3. random:", generate_random_passcode(6))
    print("4. json:", convert_dict_to_json_str({"lab": 4}))
    print("5. os:", get_current_directory_files())

    print("6. requests:", check_website_status("https://httpbin.org/status/200"))
    print("7. numpy:", calculate_array_mean([10, 20, 30]))
    print("8. pandas:\n", create_summary_dataframe({"A": [1, 2], "B": [3, 4]}))
    print("9. pillow:", create_blank_image(50, 50))
    print("10. colorama:", print_colored_message("Зелений текст"))
    print("11. bs4:", extract_title_from_html("<html><head><title>Hello</title></head>
