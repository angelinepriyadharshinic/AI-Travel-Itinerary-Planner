import pandas as pd
from app import validate_plan, is_open

def sample():
    return pd.DataFrame([
        {"attraction":"A","entry_fee":10,"visit_hours":2,"open_days":"Mon-Sun"},
        {"attraction":"B","entry_fee":20,"visit_hours":3,"open_days":"Tue-Sun"},
        {"attraction":"C","entry_fee":30,"visit_hours":7,"open_days":"Mon-Sun"},
    ])

def test_valid_plan():
    ok,_=validate_plan({"days":[{"places":["A","B"]} ]},sample(),1,"Tue")
    assert ok

def test_unknown_place_rejected():
    ok,_=validate_plan({"days":[{"places":["Z"]}]},sample(),1,"Tue")
    assert not ok

def test_over_eight_hours_rejected():
    ok,_=validate_plan({"days":[{"places":["A","C"]}]},sample(),1,"Tue")
    assert not ok

def test_closed_place_rejected():
    ok,_=validate_plan({"days":[{"places":["B"]}]},sample(),1,"Mon")
    assert not ok

def test_duplicate_rejected():
    ok,_=validate_plan({"days":[{"places":["A","A"]}]},sample(),1,"Tue")
    assert not ok

def test_wrong_number_of_days_rejected():
    ok,_=validate_plan({"days":[{"places":["A"]}]},sample(),2,"Tue")
    assert not ok

def test_empty_day_allowed():
    ok,_=validate_plan({"days":[{"places":[]}]},sample(),1,"Tue")
    assert ok

def test_json_shape_rejected():
    ok,_=validate_plan({"itinerary":[]},sample(),1,"Tue")
    assert not ok

def test_wrapped_week_range():
    assert is_open("Fri-Wed","Mon")
    assert not is_open("Fri-Wed","Thu")

def test_comma_days():
    assert is_open("Mon,Wed,Fri","Wed")
    assert not is_open("Mon,Wed,Fri","Tue")
