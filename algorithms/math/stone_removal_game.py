"""Stone Removal Game (Easy).

Time: O(1) - at most 10 turns
Space: O(1)
"""

from algorithms.test_helpers import run_tests


class Solution:
    def canAliceWin(self, n: int) -> bool:
        stones_counter = 10
        alice_turn = True

        while stones_counter > 0 and n >= stones_counter:
            n -= stones_counter
            stones_counter -= 1
            alice_turn = not alice_turn

        return not alice_turn


if __name__ == "__main__":
    cases = [
        ((1,), False),
        ((9,), False),
        ((10,), True),
        ((18,), True),
        ((19,), False),
        ((26,), False),
        ((27,), True),
        ((54,), True),
        ((55,), False),
        ((100,), False),
    ]
    raise SystemExit(run_tests(Solution().canAliceWin, cases))
