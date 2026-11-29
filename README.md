<p align="center">
  <img src="assets/icon.png" width="120" alt="VTrading"/>
</p>

<h1 align="center">VTrading</h1>

<p align="center">
  <b>个人 A 股研究与模拟交易</b><br/>
  Personal A-share research and paper trading
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow?style=flat" alt="License"></a>
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Market-CSI%20300%20%2F%20A--shares-red?style=flat" alt="A-shares">
</p>

VTrading 是 [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) 的个人分支，用来做中国大陆 A 股的研究、回测和模拟交易（沪深 300 及同类股票池）。它不是投资建议，不进行实盘下单，也不托管资金。

VTrading is a personal fork of [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) for mainland China A-share research, backtests, and paper trading. It is not investment advice and it does not place live orders.

命令仍叫 `vibe-trading`，Python 包仍叫 `vibe-trading-ai`。这样不用大规模改导入路径。产品界面和文档使用 VTrading。

详细步骤见 **[guides/a-share.md](guides/a-share.md)**（中文为主，文末有英文）。上游英文长文保留在 [README_upstream.md](README_upstream.md)，上游中文长文保留在 [README_zh.md](README_zh.md)。

## 边界

| 做 | 不做 |
|---|---|
| A 股研究、因子评测、回测 | 投资建议或收益承诺 |
| 模拟账户（网页 `/paper-trading` 与 `vibe-trading paper`） | 实盘券商下单（代码还在，默认不用） |
| 腾讯、东方财富、BaoStock、AKShare、可选 Tushare | 默认依赖付费的 Gildata |

Live broker commands such as `vibe-trading connector start` remain in the upstream tree. Their help text says they are unused here. This fork does not wire them up.

## 安装

Python 3.11+.

```bash
git clone https://github.com/smartchaos/VTrading.git
cd VTrading
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp agent/.env.example agent/.env
```

在本机编辑 `agent/.env`，只填写模型密钥。不要提交填好的 `.env`。不配置 `TUSHARE_TOKEN` 时，A 股日线走免费源：腾讯、东方财富、BaoStock、AKShare。Tushare 只是可选增强。Gildata 不在默认链上。

更多安装方式（含 Docker）见 [guides/installation.md](guides/installation.md)。

## 运行

```bash
# 沪深 300 因子评测（默认股票池就是 csi300）
vibe-trading alpha bench --zoo gtja191 --universe csi300 --period 2018-2025 --top 20

# 一次研究回测，不发送实盘订单
vibe-trading run -p "回测 600519.SH 在 2023-2024 年的 20/60 日均线策略，与买入持有 000300.SH 比较收益和回撤，计入交易成本。只做研究，不要下实盘单。"

# 本地网页
vibe-trading setup
vibe-trading serve --port 8899
```

打开 `http://127.0.0.1:8899`。模拟交易的新账户默认是 A 股。

## 模拟盘

```bash
printf '%s\n' '{"cash": 1000000, "positions": []}' > /tmp/vtrading-paper.json
vibe-trading paper create --label "A股研究" --state /tmp/vtrading-paper.json
vibe-trading paper list
```

省略 `--market` 时默认为 `cn_a`。账户只在本地账本里前进，不会向券商发单。说明见 [agent/src/tools/paper_trade/README.md](agent/src/tools/paper_trade/README.md)。

## 烟测

```bash
python -m pytest agent/tests/test_vtrading_profile.py agent/tests/test_paper_trade_golden_cn_a.py -q --tb=short
```

第一条锁定产品名、A 股模拟盘默认值和沪深 300 评测默认值。第二条用离线数据跑通 A 股模拟撮合。

## 许可

[MIT](LICENSE)。上游归属见 [NOTICE](NOTICE)。本仓库包含 HKUDS/Vibe-Trading 的软件，版权归 HKUDS 贡献者。
