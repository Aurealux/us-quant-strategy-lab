# us-quant-strategy-lab

US stock quantitative strategy research, backtesting, and performance analysis platform.

## 美股量化策略实验室：索罗斯宏观趋势派

流派：宏观趋势

## 世界前 10 代表人物

1. 乔治·索罗斯
2. 斯坦利·德鲁肯米勒
3. 保罗·都铎·琼斯
4. 瑞·达利欧
5. 朱利安·罗伯逊
6. 布鲁斯·柯夫纳
7. 路易斯·培根
8. 艾伦·霍华德
9. 迈克尔·普拉特
10. 吉姆·罗杰斯

## 观察池

SPY, QQQ, IWM, TLT, GLD, USO, UUP, XLK, XLF, XLE

## 量化规则

- 顺宏观趋势，不逆势硬扛
- 价格在 200 日均线上方才做多
- 动量强时加仓，趋势破坏时退出
- 单笔风险固定上限
- 先回测，再模拟交易

## 运行

```bash
python3 main.py
```

## 说明

- 这是公开的研究与模拟交易入门代码。
- 不包含真实账户密钥，不会自动下单。
- 先回测和模拟交易，再考虑实盘。
- 不构成投资建议。


## 当前行情模拟交易

GitHub Actions 每 15 分钟运行一次 `paper_trader.py`，只抓当前行情，不下载历史行情。
模拟账户数据保存在本仓库的 `state.json` 和 `paper_log.csv`。
这是模拟交易，不会真实下单。
