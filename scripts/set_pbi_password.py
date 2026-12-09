"""Set the password of the read-only Power BI role (pbi_reader).

Usage (Render shell): python -m scripts.set_pbi_password
If env PBI_READER_PASSWORD is set it is used (no typing in the shell); delete it afterwards.
The password is typed by the person (hidden input) and never printed or stored in git.
"""
import getpass
import os
import sys

from psycopg import sql

from integration import db


def main() -> None:
    env = os.environ.get("PBI_READER_PASSWORD", "")
    if env:
        p1 = p2 = env.strip()
    else:
        p1 = getpass.getpass("New password for pbi_reader: ")
        p2 = getpass.getpass("Repeat: ")
    if p1 != p2:
        sys.exit("Passwords do not match, nothing changed.")
    if len(p1) < 12:
        sys.exit("Use at least 12 characters, nothing changed.")
    with db.tx() as c:
        c.execute(sql.SQL("ALTER ROLE pbi_reader PASSWORD {}").format(sql.Literal(p1)))
    print("OK: pbi_reader password set.")


if __name__ == "__main__":
    main()
