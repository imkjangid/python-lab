# Experiment 1: Removing `nonlocal count` inside `make_counter`

- **Broke:** Commented out `nonlocal count` before `count += step`.
- **Error:** `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value`
- **Why:** Assigning to `count` inside `increment` makes Python treat `count` as a local variable, shadowing the enclosing one before it has been assigned.
- **Fix:** Declare `nonlocal count` to explicitly modify the enclosing scope variable.

# Experiment 2: Late-Binding Lambda inside a Loop
- **Broke**: Returned `[lambda x: x * i for i in range(3)]`.
- **Result**: Calling each function with `10` returned `[20, 20, 20]` instead of `[0, 10, 20]`.
- **Why**: Closures look up the enclosing variable `i` at **call time**, not **definition time**. After the loop finishes, `i` is `2`.
- **Fix**: Capture `i` eagerly via a default argument (`factor=i`) in simple code, or via a factory helper function (`make_multiplier(factor)`).

# Experiment 3: `mypy --strict` Cannot Infer Lambda with Extra Default Parameter
- **Broke**: Used `return [lambda x, factor=i: x * factor for i in range(3)]` in `scope_closures_typed.py`.
- **Error**: `Cannot infer type of lambda [misc]`
- **Why**: `mypy` struggles to infer the lambda signature against `Callable[[int], int]` when an extra default parameter (`factor=i`) is present.
- **Fix**: Replace the lambda with a typed inner factory function (`def make_multiplier(factor: int) -> Callable[[int], int]:`).