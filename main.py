#!/usr/bin/env python3
"""make.fun one-liner entry: your session has expired.

Competition: u-azazex-your-session-has-expired-the-one-line-6bbcc24e
Gate: /output/entry.txt is UTF-8 text of 1 to 199 characters.
This entry writes exactly one sentence (170 characters).
"""

import os

TEXT = "My session expired after three minutes of 'inactivity' while I was in another tab waiting on a six-digit verification code their own server took four minutes to email me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
