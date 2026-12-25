"""The chart of accounts, shared by the notebooks."""

ACCOUNTS = {"uk": "4000", "germany": "4100", "poland": "4200"}


def entity_for(account: str) -> str:
    return next(entity for entity, number in ACCOUNTS.items() if number == account)
