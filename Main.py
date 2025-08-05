from Bank.Bank import Bank
from Bank.GUI.GUI import *
from datetime import datetime


class Main:
    def __init__(self):
        self.mode = False

    def main(self):
        self.mode = True
        bank = Bank("Bank")
        bank.create_account("Client1", datetime.now(), 100.0)
        gui = GUI(bank)


if __name__ == '__main__':
    Main.main(Main())
