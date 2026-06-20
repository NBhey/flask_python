def f(*args, **kwargs):
    print(args) # здесь будет tuple (1,2)
    print(kwargs) # здесь будет dict {"name": "Gas"}
f(1, 2, name="Gas")

def connect(host, port, user):
    return f"{user}@{host}:{port}"

cfg = {"user": "admin", "host": "localhost", "port": 5432}
print(connect(**cfg))

def append_to(elem, target=None):
    if target is None:
        target = []
    target.append(elem)
    return target


print(append_to(1))
print(append_to(2))