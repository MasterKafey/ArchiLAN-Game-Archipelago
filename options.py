from dataclasses import dataclass

from Options import Range, PerGameCommonOptions


class NumberOfTokensInPoolOption(Range):
    """How many tokens to generate in the item pool."""
    display_name = "Number of Tokens in the pool"
    range_start = 1
    range_end = 100
    default = 10


class NumberOfTokensToWinOption(Range):
    """How many tokens to win."""
    display_name = "Number of Tokens to Win"
    range_start = 1
    range_end = 100
    default = 10


@dataclass
class ArchiLANOptions(PerGameCommonOptions):
    number_of_tokens_in_pool: NumberOfTokensInPoolOption
    number_of_tokens_to_win: NumberOfTokensToWinOption
