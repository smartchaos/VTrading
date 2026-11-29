"""Fork defaults: VTrading names itself, and A-share paper trading is the path."""

from __future__ import annotations

from cli.commands.parser import build_parser
from src.vtrading_profile import (
    CLI_DESCRIPTION,
    DEFAULT_ALPHA_UNIVERSE,
    DEFAULT_PAPER_MARKET,
    FORK_REPOSITORY,
    LIVE_BROKER_TRADING,
    PRODUCT_NAME,
    UPSTREAM_NAME,
    UPSTREAM_REPOSITORY,
)


def test_profile_names_the_fork_and_keeps_upstream_attribution() -> None:
    assert PRODUCT_NAME == "VTrading"
    assert UPSTREAM_NAME == "Vibe-Trading"
    assert UPSTREAM_REPOSITORY == "https://github.com/HKUDS/Vibe-Trading"
    assert FORK_REPOSITORY == "https://github.com/smartchaos/VTrading"
    assert DEFAULT_PAPER_MARKET == "cn_a"
    assert DEFAULT_ALPHA_UNIVERSE == "csi300"
    assert LIVE_BROKER_TRADING == "unused"


def _subcommand_help(parser, *names: str) -> str:
    current = parser
    for name in names:
        found = None
        for action in current._actions:
            choices = getattr(action, "choices", None)
            if hasattr(choices, "get") and name in choices:
                for choice_action in action._choices_actions:
                    if choice_action.dest == name:
                        found = choice_action.help
                current = choices[name]
                break
        else:
            raise AssertionError(f"missing subcommand {name}")
    if found is None:
        raise AssertionError(f"missing help for {' '.join(names)}")
    return found


def test_cli_describes_vtrading_and_defaults_paper_and_bench_to_a_shares() -> None:
    parser = build_parser()
    assert parser.description == CLI_DESCRIPTION
    paper = parser.parse_args(["paper", "create", "--label", "demo", "--state", "state.json"])
    assert paper.market == "cn_a"
    bench = parser.parse_args(["alpha", "bench", "--zoo", "gtja191"])
    assert bench.universe == DEFAULT_ALPHA_UNIVERSE
    start_help = _subcommand_help(parser, "connector", "start")
    assert start_help.startswith("Unused in VTrading")
