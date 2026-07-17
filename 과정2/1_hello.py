import os

script_dir = os.path.dirname(os.path.abspath(__file__))
test_dir = os.path.join(script_dir, "test")
file_path = os.path.join(test_dir, "hello linux.txt")

os.makedirs(test_dir, exist_ok=True)

if not os.path.exists(file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("hello linux\n")
else:
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    if "hello linux" not in content:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("hello linux\n")

