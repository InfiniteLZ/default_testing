import sys
import os
import yaml
from claude import get_challenge_data


def handle_invalid_argv():
    print("Invalid argument")
    sys.exit(1)


def new_challenge():
    directory = os.listdir("./Challenges/")
    challenge = f"./Challenges/Challenge_{len(directory)}"
    if challenge not in directory:
        os.mkdir(challenge)
    os.chdir(challenge)

    challenge = yaml.safe_load(get_challenge_data())
    with open("main.py", "w") as file:
        file.write(challenge["main.py"])
    with open("test_code.py", "w") as file:
        file.write(challenge["test_code.py"])
    with open("README.md", "w") as file:
        file.write(challenge["rules.md"])


def handle_argv():
    argv = sys.argv
    argv_1 = ["new"]

    if argv[1] == argv_1[0]:
        new_challenge()

    if not argv or not argv[1] in argv_1:
        handle_invalid_argv()


def main():
    handle_argv()


main()
