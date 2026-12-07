class AccountNotFoundError(Exception):  # Account number dorakakapothe raise chese custom error.
    pass  # Kotha behavior avasaram ledu; Exception class behavior saripothundi.


class InsufficientBalanceError(Exception):  # Balance sariponappudu ee error ni use chestham.
    pass  # Inherited Exception behavior ni use chestham.


class InvalidAccountError(Exception):  # Invalid account operation kosam custom error.
    pass  # Error class ki additional code avasaram ledu.
