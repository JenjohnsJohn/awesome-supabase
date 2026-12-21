def may_edit(user, old_owner, new_owner):
    return bool(user) and old_owner == user == new_owner


if __name__ == "__main__":
    assert may_edit("a","a","a")
    assert not may_edit("a","a","b")
    assert not may_edit("b","a","b")
    assert not may_edit(None,None,None)
    print("All examples passed")
