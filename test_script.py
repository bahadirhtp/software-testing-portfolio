def login_test(username, password):
    if username == "admin" and password == "1234":
        return "Login successful"
    return "Login failed"

print(login_test("admin", "1234"))
