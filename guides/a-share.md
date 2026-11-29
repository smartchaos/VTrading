# VTrading：A 股研究与模拟交易

English summary is at the bottom of this page.

VTrading 是 [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) 的个人分支，面向中国大陆 A 股（沪深 300 及同类股票池）的研究、回测和模拟交易。命令行入口仍是 `vibe-trading`，Python 包名仍是 `vibe-trading-ai`，避免改动上游的导入路径。

这不是投资建议，不连接实盘券商下单，也不托管资金。实盘券商能力留在上游代码里，本分支默认不用，文档里标为未使用。

## 你可以用它做什么

- 用自然语言或命令行做 A 股研究、因子评测和回测。
- 用已有数据源读取行情：腾讯、东方财富、BaoStock、AKShare、Tushare。默认不要求恒生聚源 Gildata；免费源也不会回退到 Gildata。
- 在网页 `/paper-trading` 或 `vibe-trading paper` 上做模拟账户。默认市场是 A 股（`cn_a`），只撮合模拟单，不会向券商发单。
- 因子评测默认股票池是沪深 300（`csi300`）。国泰君安 191 等因子库已经在上游里。

## 安装

需要 Python 3.11 或更新版本。

```bash
git clone https://github.com/smartchaos/VTrading.git
cd VTrading
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp agent/.env.example agent/.env
```

编辑本机的 `agent/.env`，只填你自己的模型密钥。不要把填好的 `.env` 提交进仓库。`agent/.env.example` 里的值都是占位符。

Tushare Pro 的 `TUSHARE_TOKEN` 是可选项。不填时，A 股日线仍可走腾讯、东方财富、BaoStock、AKShare 这条免费链。默认顺序是 `tencent,eastmoney,baostock,akshare,tushare,local`。

模型方面，上游支持的提供商都可以用。人在国内时，`.env.example` 里的 DashScope / 通义、DeepSeek、智谱等注释块可以直接改成本地配置。本分支不新增数据供应商。

## 运行

研究回测（不需要券商）：

```bash
vibe-trading alpha list --zoo gtja191
vibe-trading alpha bench --zoo gtja191 --universe csi300 --period 2018-2025 --top 20
vibe-trading run -p "回测 600519.SH 在 2023-2024 年的 20/60 日均线策略，与买入持有 000300.SH 比较收益和回撤，计入交易成本。只做研究，不要下实盘单。"
```

交互式命令行：

```bash
vibe-trading
```

本地网页（源码目录）：

```bash
vibe-trading setup
vibe-trading serve --port 8899
```

浏览器打开 `http://127.0.0.1:8899`。侧边栏名称是 VTrading。模拟交易页的新账户默认是 A 股、人民币。因子研究页的评测默认是沪深 300。界面语言可在侧边栏切换；浏览器为中文时会使用中文。

Docker 仍然可用，见 [安装指南](installation.md)。容器发布在 `127.0.0.1:8899`。

## 模拟交易

网页：打开 **Paper trading / 模拟交易**，新建账户。市场默认 `A-shares · CNY`。结算用已经走完的日线，不会在后台自动下单，也不会把单子送到券商。

命令行（`--market` 省略时就是 `cn_a`）：

```bash
cat > /tmp/vtrading-paper.json <<'JSON'
{"cash": 1000000, "positions": []}
JSON
vibe-trading paper create --label "A股研究" --state /tmp/vtrading-paper.json
vibe-trading paper list
```

推进账户需要 `--to-date` 和订单文件或策略路径，见 [模拟交易说明](../agent/src/tools/paper_trade/README.md)。五分钟 A 股模拟是研究用的 `paper_trade_step`，同样不发实盘单。

## 实盘

`vibe-trading connector start` 以及同类实盘运行命令仍然存在，帮助文本标明 **Unused in VTrading**。本分支不把它们当作默认路径，这次改动也不接入实盘下单。不要为了研究去配置券商实盘密钥。

## 烟测

在仓库根目录、已安装依赖的环境中：

```bash
python -m pytest agent/tests/test_vtrading_profile.py agent/tests/test_paper_trade_golden_cn_a.py -q --tb=short
```

第一条测试检查产品名、A 股模拟盘默认市场，以及沪深 300 因子评测默认值。第二条用离线假数据跑通 A 股模拟撮合，不访问网络，也不接触券商。

## 许可与归属

本仓库保持 MIT 许可证，见 [LICENSE](../LICENSE)。版权与上游说明见 [NOTICE](../NOTICE)。上游英文说明保留在 [README_upstream.md](../README_upstream.md)，上游中文说明保留在 [README_zh.md](../README_zh.md)。

---

## English

VTrading is a personal fork of HKUDS/Vibe-Trading for mainland China A-share research, backtests, and paper trading (CSI 300 and similar universes). The CLI command remains `vibe-trading` and the Python package remains `vibe-trading-ai`.

It is not investment advice and it does not place live broker orders. Live broker commands stay in the tree, labeled unused, and are not the default path.

Install from the clone above, copy `agent/.env.example` to `agent/.env` on your machine, and do not commit a filled env file. Free A-share bars use Tencent, Eastmoney, BaoStock, and AKShare. Tushare is optional. Gildata is not required and is not a fallback.

Quick start:

```bash
vibe-trading alpha bench --zoo gtja191 --universe csi300 --period 2018-2025 --top 20
vibe-trading paper create --label "A-share research" --state /tmp/vtrading-paper.json
```

`--market` defaults to `cn_a`. Smoke-check:

```bash
python -m pytest agent/tests/test_vtrading_profile.py agent/tests/test_paper_trade_golden_cn_a.py -q --tb=short
```
