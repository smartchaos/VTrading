"""Product profile for the VTrading fork.

The installable package and the ``vibe-trading`` command keep their upstream
names so imports and scripts from HKUDS/Vibe-Trading still work. This module
only records the product-facing defaults for this personal A-share fork.
"""

from __future__ import annotations

PRODUCT_NAME = "VTrading"
UPSTREAM_NAME = "Vibe-Trading"
UPSTREAM_REPOSITORY = "https://github.com/HKUDS/Vibe-Trading"
FORK_REPOSITORY = "https://github.com/smartchaos/VTrading"

# Paper accounts and factor benches start on mainland A-shares.
DEFAULT_PAPER_MARKET = "cn_a"
DEFAULT_ALPHA_UNIVERSE = "csi300"

# Live broker order entry ships in the upstream tree and is not the path this
# fork runs. Research and paper trading never call it.
LIVE_BROKER_TRADING = "unused"

CLI_DESCRIPTION = (
    "VTrading — A-share research, backtests and paper trading "
    "(command: vibe-trading). Not investment advice and not live trading."
)

PAPER_COMMAND_HELP = "Forward paper accounts, A-shares by default; never places real orders"

PAPER_MARKET_HELP = "Paper market. Default cn_a (A-shares). Does not place real orders."

LIVE_RUNNER_HELP_PREFIX = "Unused in VTrading (no live orders). "
