# python-lab

Hands-on "Build & Break It" labs for intermediate and advanced Python 3.11+.  
I write the code, break it on purpose, fix it, and note down why it broke.

Explanatory notes live in [PythonProbs](https://github.com/imkjangid/PythonProbs).

## Setup

Requires `uv` and CPython `3.11+`.

```bash
git clone [https://github.com/imkjangid/python-lab.git](https://github.com/imkjangid/python-lab.git)
cd python-lab
uv sync
```

## Run a lab

```bash
uv run python lab0_decorators_async/decorators.py
uv run pytest lab0_decorators_async
uv run mypy --strict lab0_decorators_async
```

## Progress & Modules

| Done | Lab | Topic | Scope & Verification | Hours |
| :---: | :--- | :--- | :--- | :---: |
| ✅ | `lab0_decorators_async` | Async & Decorators | `functools.wraps`, parameterized retry wrappers, generator teardown, `asyncio.gather` vs sequential timing, `to_thread` offloading, `Annotated`, exception chaining. | 6 |
| ✅ | `lab1_scope` | Scope & Closures | LEGB resolution edge cases, `UnboundLocalError`, `global`/`nonlocal`, closure cell inspection, late-binding loop captures, `locals()`/`globals()` mutability. | 4 |
| ⬜ | `lab2_memory` | Memory & GC | `sys.getrefcount` tracking, cyclic garbage collection via `gc`, `WeakValueDictionary`, `weakref.finalize`, string interning and small-int caching. | 6 |
| ⬜ | `lab3_dataclasses` | Dataclasses & Profiling | Mutable defaults, `frozen=True` shallow immutability, `__post_init__` invariants, `slots=True` inheritance pitfalls, `tracemalloc` memory benchmarks. | 4 |
| ⬜ | `lab4_typing` | Generics & Protocols | `Generic[T]`, structural typing with `Protocol`, collection variance (`Sequence` vs `list`), narrowing `X \| None` under `mypy --strict`. | 4 |
| ⬜ | `lab5_abc` | ABC vs Protocol | Nominal inheritance (`ABC`) vs structural subtyping (`Protocol`), `register()` behavior, runtime vs static signature checks. | 2 |
| ⬜ | `lab6_context_managers` | Context Managers | `__enter__`/`__exit__` semantics, exception suppression pitfalls, `@contextmanager` teardown safety, single-use generators, nested LIFO order. | 4 |
| ⬜ | `mini_project` | Seat Ledger | `ledger.py`: atomic booking with rollback, slotted immutable dataclasses, weakref cache, closure-based IDs, `ABC` repositories, `Protocol` notifiers. | 4 |

**Total:** 34 hours

## How I work through a lab

1. Sketch the `PSEUDO.md` pseudocode / mental pattern before writing real Python.
2. Predict the result before running the code.
3. Break it, read the full error, then fix it.
4. Add a test that proves the fix.
5. Write `NOTES.md` in my own words.
6. Rebuild it from a blank file after 3 days.

A lab is ✅ only when its tests pass, `mypy --strict` passes, and I have redone it from memory.  
Where a lab asks for a type error on purpose, I note the `mypy` message and then fix it.

## `NOTES.md`

```markdown
# Experiment N: topic
**Broke:** what I did
**Error:** the exact message
**Why:** the reason, in my words
**Fix:** what changed
```


## License

This project is licensed under the [MIT License](LICENSE).