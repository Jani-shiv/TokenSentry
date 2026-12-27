from token_cost import estimate

assert estimate("") == 0
assert estimate("hello world") == 3
assert estimate("x" * 400) == 100
print("PASS token_cost estimates")
