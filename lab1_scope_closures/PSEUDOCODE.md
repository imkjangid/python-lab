# 1. LEGB Scope Rule (`calculate_price`)

TAX_RATE = 0.18                      # Global scope

FUNCTION calculate_price(base_price):
    discount = 50                    # Enclosing scope
    FUNCTION apply_tax():
        taxable_amount = base_price - discount
        RETURN taxable_amount * (1 + TAX_RATE)
    RETURN apply_tax()

# 2. Closure with `nonlocal` (`make_counter`)

FUNCTION make_counter(start=0):
    count = start
    FUNCTION increment(step=1):
        NONLOCAL count               # Bind to enclosing variable
        count = count + step
        RETURN count
    RETURN increment

# 3. Late-Binding Closure Trap (`make_multipliers`)

# Buggy: captures loop variable `i` by reference (final value = 2)
FUNCTION make_multipliers_buggy():
    RETURN [LAMBDA x: x * i FOR i IN range(3)]

# Fixed: captures current value of `i` eagerly at creation time
FUNCTION make_multipliers_fixed():
    FUNCTION make_multiplier(factor):
        FUNCTION multiply(x):
            RETURN x * factor
        RETURN multiply
    RETURN [make_multiplier(i) FOR i IN range(3)]