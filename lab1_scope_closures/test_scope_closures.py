from scope_closures_typed import (
    calculate_price,
    make_counter,
    make_multipliers_buggy,
    make_multipliers_fixed,
)

def test_calculate_price() -> None:
    # (1050.0 - 50) * 1.18 = 1180.0
    assert calculate_price(1050.0) == 1180.0
    
def test_make_counter_maintains_isolated_state() -> None:
    counter_a = make_counter(10)
    counter_b = make_counter(100)
    
    assert counter_a(1) == 11
    assert counter_a(5) == 16
    assert counter_b(1) == 101
    
def test_late_binding() -> None:
    buggy_results = [fn(10) for fn in make_multipliers_buggy()]
    fixed_results = [fn(10) for fn in make_multipliers_fixed()]
    
    assert buggy_results == [20, 20, 20]
    assert fixed_results == [0, 10, 20]