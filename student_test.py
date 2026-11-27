from student import information
def test_student_details_given():
    assert information("shreya",101,"Hubbali")== ("shreya" , 101 , "Hubballi")
def test_student_details_not_provided ():
    assert information("unknown",0, "unknown")== ("unknown",0, "unknown")     