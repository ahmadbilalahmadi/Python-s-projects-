import sqlite3

def setup_accounts(conn):
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS accounts")
    cursor.execute("""
        CREATE TABLE accounts (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            balance REAL NOT NULL CHECK(balance >= 0)
        )
    """)
    cursor.executemany(
        "INSERT INTO accounts (id, name, balance) VALUES (?, ?, ?)",
        [
            (1, "Account A - Farhad", 1000.00),
            (2, "Account B - Sana", 450.00),
        ]
    )
    conn.commit()

def display_balances(conn, title):
    print(f"\n--- {title} ---")
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, balance FROM accounts ORDER BY id")
    for acc_id, name, balance in cursor.fetchall():
        print(f"ID {acc_id} | {name}: ${balance:.2f}")

def transfer_funds(conn, from_id, to_id, amount):
    print(f"\nAttempting transfer of ${amount:.2f} from ID {from_id} to ID {to_id}...")
    cursor = conn.cursor()
    try:
        conn.execute("BEGIN")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")

        cursor.execute("SELECT balance FROM accounts WHERE id = ?", (from_id,))
        sender = cursor.fetchone()
        cursor.execute("SELECT balance FROM accounts WHERE id = ?", (to_id,))
        receiver = cursor.fetchone()

        if sender is None or receiver is None:
            raise ValueError("One or both account IDs do not exist.")

        if sender[0] < amount:
            raise ValueError(f"Insufficient funds (Available: ${sender[0]:.2f}).")

        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, from_id)
        )
        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, to_id)
        )

        conn.commit()
        print("Transaction committed successfully.")
    except (sqlite3.Error, ValueError) as exc:
        conn.rollback()
        print(f"Transaction rolled back: {exc}")

def main():
    conn = sqlite3.connect("bank_transactions.db")
    setup_accounts(conn)

    display_balances(conn, "Initial Balances")
    transfer_funds(conn, 1, 2, 300.00)
    display_balances(conn, "Balances After Valid Transfer")

    transfer_funds(conn, 1, 2, 950.00)
    display_balances(conn, "Balances After Failed Transfer (Rolled Back)")

    conn.close()

if __name__ == "__main__":
    main()
