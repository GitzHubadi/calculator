from batch_calculator import process_calculation
# Valid inputs
assert process_calculation("add","4","6") == ("OK",10.0,"")
assert process_calculation("subtract","2","5") == ("OK",-3.0,"")
assert process_calculation("multiply","4","2") == ("OK",8.0,"")
assert process_calculation("divide","5","2") == ("OK",2.5,"")
# Invalid inputs
assert process_calculation("power","4","3") == ("ERROR","","UNKNOWN_OPERATION")
assert process_calculation("divide","19","0") == ("ERROR","","DIVISION_BY_ZERO")
assert process_calculation("add","home","alone") == ("ERROR","","INVALID_NUMBER")