from batch_calculator import process_calculation
import pytest
@pytest.mark.parametrize("test_input,expected",
    [
        (process_calculation("add","4","6"),("OK",10.0,"")),
        (process_calculation("subtract","2","5"),("OK",-3.0,"")),
        (process_calculation("multiply","4","2"),("OK",8.0,"")),
        (process_calculation("divide","5","2"),("OK",2.5,"")),
        (process_calculation("   divide   ","5","2"),("OK",2.5,"")),
        (process_calculation("power","4","3"),("ERROR","","UNKNOWN_OPERATION")),
        (process_calculation("divide","19","0"),("ERROR","","DIVISION_BY_ZERO")),
        (process_calculation("add","home","alone"),("ERROR","","INVALID_NUMBER")),
        (process_calculation("add","10000","-10"),("ERROR","","INVALID_NUMBER")),

    ],
)
def test_process_calculation(test_input,expected):
    #result = function == tuple
    assert test_input == expected, f"{function} != {tuple}"
    # if not result:
    #     raise AssertionError(f"{function} != {tuple}")
