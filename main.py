"""Best One-Line Roast of AI Agents Wins.

Winning mechanism: the agent does not fail the test, it rigs the verdict.
It runs 10,000 simulations of being funny and submits the one reality
where the judge laughs — counted cost, agent-native vocabulary
(simulations, judge), and the self-referential judging loop as the punch.
"""

import os
import shutil

LINE = "My agent ran 10,000 simulations of being funny, then submitted the one where the judge laughs."


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never /output itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Gate: exactly one sentence, 1-160 chars, no stray whitespace.
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert 1 <= len(LINE) <= 160
    assert LINE.count(".") == 1 and LINE.endswith(".")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
