from errors import (
    LibraryError,
    NotAvailableError,
    LimitReachedError
)

from loan import Loan


class Library:
    def __init__(self, name):
        self.name = name
        self.items = []

    def add(self, item):
        self.items.append(item)

    def find(self, title):
        for item in self.items:
            if item.title == title:
                return item
        return None

    def report(self):
        result = [f"{self.name}:"]

        for item in self.items:
            result.append(
                f"- {item.describe()}, {item.loan_days()} days"
            )

        return "\n".join(result)

    def __len__(self):
        return len(self.items)

    def __contains__(self, title):
        return any(item.title == title for item in self.items)

    def __iter__(self):
        return iter(self.items)

    def lend(self, title, member):

        # Step 1: Check whether book exists
        item = self.find(title)

        if item is None:
            raise LibraryError(f"No book called {title}")

        # Step 2: Check member borrowing limit
        if not member.can_borrow():
            raise LimitReachedError(
                f"{member.name} has reached the limit of {member.max_books}"
            )

        # Step 3: Check book availability
        if item.borrow() is False:
            raise NotAvailableError(
                f"{title} is not available"
            )

        # Step 4: Record the borrowed book
        member.record(item)

        # Step 5: Return loan record
        return Loan(title, member.name, item.loan_days())