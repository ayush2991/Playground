def greet(name: str = "") -> None:
    if name:
        print(f"hello {name}")
    else:
        print(f"hello world")

if __name__ == "__main__":
    greet("alex")
    greet()