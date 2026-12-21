# Awesome Supabase

Test ownership before and after a row update.

## Decision

Use USING to check the stored owner and WITH CHECK to evaluate the proposed owner. Compare an ordinary edit with an attempt to transfer the row. Exercise both cases as signed-in users and include an anonymous request. Verify the corresponding SELECT policy too.

## Reading path

1. [Identify the authenticated principal](https://supabase.com/docs/guides/auth/users)
2. [Read policy examples](https://supabase.com/docs/guides/database/postgres/row-level-security)
3. [Run database tests](https://supabase.com/docs/guides/database/testing)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def may_edit(user, old_owner, new_owner):
    return bool(user) and old_owner == user == new_owner

assert may_edit("a","a","a")
assert not may_edit("a","a","b")
assert not may_edit("b","a","b")
assert not may_edit(None,None,None)
```

## Limitations

A pure predicate for one owner column. Test effective grants and all combined database policies with real roles before deployment. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
