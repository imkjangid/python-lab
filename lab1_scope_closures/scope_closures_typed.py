from collections.abc import Callable

# ================================================
# PART 1: LEGB SCOPE RULE (mypy --strict)
# ================================================

TAX_RATE: float = 0.18 # Global scope

def calculate_price(base_price: float) -> float:
    # Enclosing scope
    discount: float = 50.0
    
    def apply_tax() -> float:
        # Local scope can read Enclosing & Global variables
        taxable_amount = base_price - discount
        return taxable_amount * (1 + TAX_RATE)
    
    return apply_tax()

# ================================================
# PART 2: CLOSURES & `nonlocal`
# ================================================

def make_counter(start: int = 0) -> Callable[[int], int]:
    count = start
    
    def increment(step: int = 1) -> int:
        nonlocal count # Modify enclosing variable instead of creating a new local one
        count += step
        return count
    
    return increment

# ================================================
# PART 3: LATE-BINDING CLOSURE TRAP
# ================================================

def make_multipliers_buggy() -> list[Callable[[int], int]]:
    # BUG: all lambdas capture the SAME variable `i`, which ends up being 2
    return [lambda x: x * i for i in range(3)]

def make_multipliers_fixed() -> list[Callable[[int], int]]:
    # FIX: bind current value of `i` as a default argument at creation time
    def make_multiplier(factor: int) -> Callable[[int], int]:
        def multiply(x: int) -> int:
            return x * factor
        
        return multiply
    
    return [make_multiplier(i) for i in range(3)]

if __name__ == "__main__":
    print("--- 1. LEGB Scope ---")
    print("Final price:", calculate_price(1020.0))
    
    print("\n--- 2. Closure with nonlocal ---")
    counter_a = make_counter(10)
    counter_b = make_counter(100)
    print("counter_a:", counter_a(1), counter_a(5))
    print("counter_b:", counter_b(1))
    
    print("\n--- 3. Late-Binding Closure Trap ---")
    buggy = [fn(10) for fn in make_multipliers_buggy()]
    fixed = [fn(10) for fn in make_multipliers_fixed()]
    print("Buggy (expected [0, 10, 20]):", buggy)
    print("Fixed (expected [0, 10, 20]):", fixed)