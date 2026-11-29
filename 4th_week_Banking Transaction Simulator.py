class BankingError(Exception):
    pass


class InvalidAmountError(BankingError):
    pass


class InsufficientFundsError(BankingError):
    pass


class Account:
    def __init__(self, balance: float = 0.0):
        self.balance = balance
        self.transaction_log: list[str] = []

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise InvalidAmountError("deposit amount must be positive.")
        self.balance += amount
        self.transaction_log.append(f"deposited: {amount}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise InvalidAmountError("“withdrawal amount must be positive.”")
        if amount > self.balance:
            raise InsufficientFundsError("insufficient funds for withdrawal.")
        self.balance -= amount
        self.transaction_log.append(f"withdrew: {amount}")

    def save_transactions(self, filename: str) -> None:
        try:
            with open(filename, "a", encoding="utf-8") as file:
                for record in self.transaction_log:
                    file.write(record + "\n")

            self.transaction_log.clear()
        except OSError as error:
            raise BankingError(f"could not save transactions: {error}") from error


def homework_banking_simulator():
    print("\n homework: banking transaction simulator ")
    account = Account(100)

    # scenario 1: successful deposit
    try:
        account.deposit(50)
        print(“deposit successful. balance:”, account.balance)
    except InvalidAmountError as e:
        print(“error:”, e)

    # scenario 2: invalid amount
    try:
        account.deposit(-10)
    except InvalidAmountError as e:
        print(“error:”, e)

    # scenario 3: insufficient funds
    try:
        account.withdraw(500)
    except InsufficientFundsError as e:
        print(“error:”, e)

    # scenario 4: successful withdrawal
    try:
        account.withdraw(30)
        print(“withdrawal successful. balance:”, account.balance)
    except InsufficientFundsError as e:
        print(“error:”, e)

    # scenario 5: file save
    try:
        account.save_transactions(“transactions.txt”)
        print(“transactions saved to file.”)
    except bankingerror as e:
        print(“file error:”, e)

    # scenario 6: unsupported menu option simulation
    try:
        menu_option = “x”
        if menu_option not in (“d”, “w”, “q”):
            raise valueerror(f”unsupported menu option: {menu_option}”)
    except valueerror as e:
        print(“menu error:”, e)

    print(“\nfinal balance:”, account.balance)


# ==========================================
# main entry
# ==========================================
if __name__ == “__main__”:
    # interactive labs are commented out so the file can run automatically.
    # safe_calculator()
    # lab_3_robust_file_reader()

    lab_2_grade_validator()
    homework_banking_simulator()
