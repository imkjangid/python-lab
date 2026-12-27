# ================================================
# PART 1: LEGB SCOPE RULE
# ================================================

TAX_RATE = 0.18 # Global scope

def calculate_price(base_price):
    # Enclosing scope
    discount = 50
    
    def apply_tax():
        # Local scope can read Enclosing & Global variables
        taxable_amount = base_price - discount
        return taxable_amount * (1 + TAX_RATE)
    
    return apply_tax()

# ================================================
# PART 2: CLOSURES & `nonlocal`
# ================================================

def make_counter(start=0):
    count = start
    
    def increment(step=1):
        # Modify enclosing variable instead of creating a new local one
        nonlocal count # [ BREAK-IT: comment this]
        count += step
        return count
    
    return increment

# ================================================
# PART 3: LATE-BINDING CLOSURE TRAP
# ================================================

def make_multipliers_buggy():
    # BUG: all lambdas capture the SAME variable `i`, which ends up being 2
    return [lambda x: x * i for i in range(3)]

def make_multipliers_fixed():
    # FIX: bind current value of `i` as a default argument at creation time
    return [lambda x, factor=i: x * factor for i in range(3)]

if __name__ == "__main__":
    print("--- 1. LEGB Scope ---")
    print("Final price:", calculate_price(1050))
    
    print("\n--- 2. Closure with nonlocal ---")
    counter_a = make_counter(10)
    counter_b = make_counter(100)
    print("counter_a:", counter_a(), counter_a(5))
    print("counter_b:", counter_b())
    
    print("\n--- 3. Late-Binding Closure Trap ---")
    buggy = [fn(10) for fn in make_multipliers_buggy()]
    fixed = [fn(10) for fn in make_multipliers_fixed()]
    print("Buggy (expected [0, 10, 20]):", buggy)
    print("Fixed (expected [0, 10, 20]):", fixed)