import argparse
import string
import random


class Password:
    # initialize password and specified characteristics
    def __init__(self, length, symbols, mixed):
        self.password = ""
        self.length = length
        self.symbols = symbols
        self.mixed = mixed

    def generate_password(self):
        # reset password each time function's called
        self.password = ""

        # available characters for password starting with only lowercase letters and numbers
        char_list = string.ascii_lowercase + string.digits

        # include symbols and uppercase letters to available characters if applicable
        if self.symbols:
            char_list += string.punctuation
        if self.mixed:
            char_list += string.ascii_uppercase

        # randomly generate password from list of available characters
        for i in range(self.length):
            self.password += (random.choice(char_list))

        return self.password


def parse_args():
    parser = argparse.ArgumentParser()
    # create required length argument and optional symbols and mixed arguments
    parser.add_argument("length", type=int, help="Length of password")
    parser.add_argument("--symbols", action="store_true", help="Include special characters")
    parser.add_argument("--mixed", action="store_true", help="Include mixed characters")

    return parser.parse_args()


def main():
    # get arguments from parser function
    args = parse_args()
    # initialize a password object from args, then generate and print password
    password = Password(args.length, args.symbols, args.mixed)
    password.generate_password()
    print(f"Generated password: {password.password}")


if __name__ == "__main__":
    main()
