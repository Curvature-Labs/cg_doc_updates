# CoinGlass API V4 Complete Documentation

> Source: https://docs.coinglass.com
> Generated: 2026-01-27 23:46:07 UTC
> Total Endpoints: 159

---

## Table of Contents

- [🔰 Introduction](#-introduction)
- [🔐 Authentication](#-authentication)
- [❗ Errors & Rate Limits](#-errors-rate-limits)
- [🔍 Endpoint Overview](#-endpoint-overview)
- [📝 Change Log](#-change-log)
- [Supported Coins](#supported-coins)
- [Supported Exchanges](#supported-exchanges)
- [Supported Exchange and Pairs](#supported-exchange-and-pairs)
- [Coins Markets](#coins-markets)
- [Pairs Markets](#pairs-markets)
- [Coins Price Change](#coins-price-change)
- [Price History (OHLC)](#price-history-ohlc)
- [Delisted Pairs](#delisted-pairs)
- [Exchange Rank](#exchange-rank)
- [History (OHLC)](#history-ohlc)
- [Aggregated History (OHLC)](#aggregated-history-ohlc)
- [Aggregated Stablecoin Margin History (OHLC)](#aggregated-stablecoin-margin-history-ohlc)
- [Aggregated Coin Margin History (OHLC)](#aggregated-coin-margin-history-ohlc)
- [Exchange List](#exchange-list)
- [Exchange History Chart](#exchange-history-chart)
- [History (OHLC)](#history-ohlc)
- [OI Weight History (OHLC)](#oi-weight-history-ohlc)
- [Vol Weight History (OHLC)](#vol-weight-history-ohlc)
- [Exchange List](#exchange-list)
- [Cumulative Exchange List](#cumulative-exchange-list)
- [Arbitrage](#arbitrage)
- [Global Account Ratio](#global-account-ratio)
- [Top Account Ratio History](#top-account-ratio-history)
- [Top Position Ratio History](#top-position-ratio-history)
- [Exchange Taker Buy/Sell Ratio](#exchange-taker-buysell-ratio)
- [Net Long/Short Position](#net-longshort-position)
- [Net Long/Short Position (v2)](#net-longshort-position-v2)
- [Pair Liquidation History](#pair-liquidation-history)
- [Coin Liquidation History](#coin-liquidation-history)
- [Liquidation Coin List](#liquidation-coin-list)
- [Liquidation Exchange List](#liquidation-exchange-list)
- [Liquidation Order](#liquidation-order)
- [Pair Liquidation Heatmap Model1](#pair-liquidation-heatmap-model1)
- [Pair Liquidation Heatmap Model2](#pair-liquidation-heatmap-model2)
- [Pair Liquidation Heatmap Model3](#pair-liquidation-heatmap-model3)
- [Coin Liquidation Heatmap Model1](#coin-liquidation-heatmap-model1)
- [Coin Liquidation Heatmap Model2](#coin-liquidation-heatmap-model2)
- [Coin Liquidation Heatmap Model3](#coin-liquidation-heatmap-model3)
- [Pair Liquidation Map](#pair-liquidation-map)
- [Coin Liquidation Map](#coin-liquidation-map)
- [Liquidation Max Pain](#liquidation-max-pain)
- [Pair Orderbook Bid&Ask(±range)](#pair-orderbook-bidaskrange)
- [Coin Aggregated Orderbook Bid&Ask(±range)](#coin-aggregated-orderbook-bidaskrange)
- [Orderbook Heatmap](#orderbook-heatmap)
- [Large Open Orders (Order Book)](#large-open-orders-order-book)
- [Large Open Orders (Order Book History)](#large-open-orders-order-book-history)
- [Hyperliquid Whale Alert](#hyperliquid-whale-alert)
- [Hyperliquid Whale Position](#hyperliquid-whale-position)
- [Hyperliquid Wallet Positions by Coin](#hyperliquid-wallet-positions-by-coin)
- [Hyperliquid Wallet Positions by Address](#hyperliquid-wallet-positions-by-address)
- [Hyperliquid Wallet Positions Distribution](#hyperliquid-wallet-positions-distribution)
- [Hyperliquid Wallet PNL Distribution](#hyperliquid-wallet-pnl-distribution)
- [Pair Taker Buy/Sell History](#pair-taker-buysell-history)
- [Coin Taker Buy/Sell History](#coin-taker-buysell-history)
- [Footprint History (90d)](#footprint-history-90d)
- [Cumulative Volume Delta (CVD)](#cumulative-volume-delta-cvd)
- [Aggregated Cumulative Volume Delta (CVD)](#aggregated-cumulative-volume-delta-cvd)
- [Coin NetFlow](#coin-netflow)
- [Supported Coins](#supported-coins)
- [Suported Exchange and Pairs](#suported-exchange-and-pairs)
- [Coins Markets](#coins-markets)
- [Pairs Markets](#pairs-markets)
- [Price OHLC History](#price-ohlc-history)
- [Pair Orderbook Bid&Ask(±range)](#pair-orderbook-bidaskrange)
- [Coin Orderbook Bid&Ask(±range)](#coin-orderbook-bidaskrange)
- [Orderbook Heatmap](#orderbook-heatmap)
- [Large Orderbook](#large-orderbook)
- [Large Orderbook History](#large-orderbook-history)
- [Pair Taker Buy/Sell History](#pair-taker-buysell-history)
- [Coin Taker Buy/Sell History](#coin-taker-buysell-history)
- [Footprint History (90d)](#footprint-history-90d)
- [Cumulative Volume Delta (CVD)](#cumulative-volume-delta-cvd)
- [Aggregated Cumulative Volume Delta (CVD)](#aggregated-cumulative-volume-delta-cvd)
- [Coin NetFlow](#coin-netflow)
- [Option Max Pain](#option-max-pain)
- [Options Info](#options-info)
- [Exchange Open Interest History](#exchange-open-interest-history)
- [Exchange Volume History](#exchange-volume-history)
- [Exchange Assets](#exchange-assets)
- [Exchange Balance List](#exchange-balance-list)
- [Exchange Balance Chart](#exchange-balance-chart)
- [Exchange On-chain Transfers (ERC-20)](#exchange-on-chain-transfers-erc-20)
- [Whale Transfer](#whale-transfer)
- [Token Unlock List](#token-unlock-list)
- [Token Vesting](#token-vesting)
- [Bitcoin ETF List](#bitcoin-etf-list)
- [Hong Kong ETF Flows History](#hong-kong-etf-flows-history)
- [ETF NetAssets History](#etf-netassets-history)
- [ETF Flows History](#etf-flows-history)
- [ETF Premium/Discount History](#etf-premiumdiscount-history)
- [ETF History](#etf-history)
- [ETF Price History](#etf-price-history)
- [ETF Detail](#etf-detail)
- [ETF AUM](#etf-aum)
- [ETF NetAssets History](#etf-netassets-history)
- [Ethereum ETF List](#ethereum-etf-list)
- [ETF Flows History](#etf-flows-history)
- [Holdings List](#holdings-list)
- [Premium History](#premium-history)
- [ETF Flows History](#etf-flows-history)
- [ETF Flows History](#etf-flows-history)
- [Coin RSI List](#coin-rsi-list)
- [Pair RSI](#pair-rsi)
- [Moving Average (MA)](#moving-average-ma)
- [Exponential Moving Average (EMA)](#exponential-moving-average-ema)
- [Bollinger Bands (BOLL)](#bollinger-bands-boll)
- [Moving Average Convergence Divergence (MACD)](#moving-average-convergence-divergence-macd)
- [Futures Basis](#futures-basis)
- [Whale Index](#whale-index)
- [CGDI Index](#cgdi-index)
- [CDRI Index](#cdri-index)
- [Average True Range](#average-true-range)
- [Coinbase Premium Index](#coinbase-premium-index)
- [Bitfinex Margin Long/Short](#bitfinex-margin-longshort)
- [Borrow Interest Rate](#borrow-interest-rate)
- [AHR999](#ahr999)
- [Bull Market Peak Indicators](#bull-market-peak-indicators)
- [Puell-Multiple](#puell-multiple)
- [Stock-to-Flow Model](#stock-to-flow-model)
- [Pi Cycle Top Indicator](#pi-cycle-top-indicator)
- [Golden-Ratio-Multiplier](#golden-ratio-multiplier)
- [Bitcoin Profitable Days](#bitcoin-profitable-days)
- [Bitcoin-Rainbow-Chart](#bitcoin-rainbow-chart)
- [Crypto Fear & Greed Index](#crypto-fear-greed-index)
- [StableCoin MarketCap History](#stablecoin-marketcap-history)
- [Bitcoin Bubble Index](#bitcoin-bubble-index)
- [Tow Year Ma Multiplier](#tow-year-ma-multiplier)
- [200-Week Moving Avg Heatmap](#200-week-moving-avg-heatmap)
- [Altcoin Season Index](#altcoin-season-index)
- [Bitcoin Short Term Holder SOPR](#bitcoin-short-term-holder-sopr)
- [Bitcoin Long Term Holder SOPR](#bitcoin-long-term-holder-sopr)
- [Bitcoin Short Term Holder Realized Price](#bitcoin-short-term-holder-realized-price)
- [Bitcoin Long Term Holder Realized Price](#bitcoin-long-term-holder-realized-price)
- [Bitcoin Short Term Holder Supply](#bitcoin-short-term-holder-supply)
- [Bitcoin Long Term Holder Supply](#bitcoin-long-term-holder-supply)
- [Bitcoin RHODL Ratio](#bitcoin-rhodl-ratio)
- [Bitcoin Reserve Risk](#bitcoin-reserve-risk)
- [Bitcoin Active Addresses](#bitcoin-active-addresses)
- [Bitcoin New Addresses](#bitcoin-new-addresses)
- [Bitcoin Net Unrealized PNL](#bitcoin-net-unrealized-pnl)
- [Bitcoin Correlations](#bitcoin-correlations)
- [Bitcoin Macro Oscillator (BMO)](#bitcoin-macro-oscillator-bmo)
- [Options/Futures OI Ratio](#optionsfutures-oi-ratio)
- [Bitcoin vs Global M2 Supply & Growth](#bitcoin-vs-global-m2-supply-growth)
- [Bitcoin vs US M2 Supply & Growth](#bitcoin-vs-us-m2-supply-growth)
- [Bitcoin Dominance](#bitcoin-dominance)
- [Exchanges Assets Transparency](#exchanges-assets-transparency)
- [Futures vs Spot Volume Ratio](#futures-vs-spot-volume-ratio)
- [Economic Data](#economic-data)
- [News](#news)
- [Getting Started](#getting-started)
- [Liquidation Order](#liquidation-order)
- [Futures Trade Order](#futures-trade-order)
- [Version 3.0](#version-30)

---

#### 🔰 Introduction

**CoinGlass API V4 Overview (Crypto Data API)**

CoinGlass API V4 is a professional-grade crypto market data and analytics API, delivering unified access to real-time and historical data across derivatives, options, spot, ETF and on-chain markets from major global cryptocurrency exchanges. Built as the next-generation evolution of the CoinGlass data platform, V4 introduces a more structured, scalable, and analytics-focused API architecture.

Originally recognized for its industry-leading crypto derivatives data, CoinGlass API has long provided reliable and deeply structured metrics including open interest, funding rates, liquidation events, liquidation heatmaps, liquidation maps, long/short ratios, and derivatives market flows. With the launch of API V4, CoinGlass significantly expands its capabilities into advanced market structure and analytics, covering spot order books, order flow data with L2 and L3 order book depth, whale and large-position activity, ETF net flows, on-chain reserves, and macro crypto market indicators.

Designed for production-grade use, CoinGlass API V4 supports thousands of trading pairs and hundreds of digital assets across multiple market types, with standardized schemas, improved consistency, and scalable access patterns. It is widely used by retail traders, quantitative trading teams, institutions, data platforms, and developers to power research, strategy development, risk monitoring, and real-time market analysis.

Key Highlights of CoinGlass API V4

✅Aggregated data from leading global exchanges, including Binance, OKX, Bybit, Coinbase and more, across derivatives and spot markets

✅Extensive derivatives and options coverage, supporting over 2,000 crypto derivatives and global options instruments

✅Fine-grained real-time and historical access, including funding rates, open interest, price OHLC, liquidation flows, long/short ratios, whale metrics, and market structure data

✅Advanced order book and order flow analytics, with L2 and L3 order book depth, liquidity distribution, and large order tracking

✅Expanded macro and on-chain datasets, covering ETF flows, on-chain reserves, ERC20 transfers, and macro indicators such as Crypto Fear & Greed, Stock-to-Flow, and Rainbow Charts

✅Developer-friendly RESTful API design, featuring consistent response schemas, pagination, filtering, and scalable, production-ready structures

CoinGlass API V4 enables users to monitor market dynamics, analyze risk and liquidity, identify strategic opportunities, and build data-driven crypto trading and research systems with greater speed, precision, and reliability.

<br />

Some endpoints will require an API Key. Please refer to [this page](https://www.coinglass.com/pricing).

1.[Register your coinglass account](https://www.coinglass.com/signup)

2.[Log in](https://www.coinglass.com/login)

3.[Check API Key](https://www.coinglass.com/user)

The base endpoinpus: [\<https://open-api-v4.coinglass.com>]()

All endpoints return either a JSON object or array.

<br />


---


#### 🔐 Authentication

All requests to the CoinGlass API require authentication using a unique, user-specific API Key.

Requests without a valid API Key or missing headers will be rejected with an authentication error.

<br />

🧾 **How to Get an API Key**

To get started, log in to your account and generate your API Key from your [API Key Dashboard](https://www.coinglass.com/account).

✅ **Example Usage**

```json curl
curl -X GET "https://open-api-v4.coinglass.com/api/futures/supported-coins" \
  -H "accept: application/json" \
  -H "CG-API-KEY: YOUR_API_KEY"
```

<br />

📦 **Header Requirement**

Every request must include the following HTTP header:

CG-API-KEY: your\_api\_key\_here

If this header is missing or the API Key is invalid, the request will be denied with a 401 Unauthorized error. ❗

<br />

**Response Headers:**

<br />

* `API-KEY-MAX-LIMIT`: Indicates the maximum allowed request limit for your API key (per minute).
* `API-KEY-USE-LIMIT`: Shows the current usage count of your API key (requests made in the current time period).


---


#### ❗ Errors & Rate Limits

📡  **API Response Status Codes**

The CoinGlass API uses standard HTTP status codes to indicate the success or failure of your requests. Refer to the table below for a quick understanding of common response codes:

| Status Code | Description                                |
| :---------- | :----------------------------------------- |
| 0           | Successful Request                         |
| 400         | Missing or invalid parameters              |
| 401         | Invalid or missing API key                 |
| 404         | The requested resource does not exist      |
| 405         | Unsupported HTTP method                    |
| 408         | The request took too long to complete      |
| 422         | Parameters valid but not acceptable        |
| 429         | Rate limit exceeded                        |
| 500         | An unexpected error occurred on the server |

🚦 **Rate Limits**

The rate limit is depending on the paid plan that you're subscribed to. [this page](https://www.coinglass.com/pricing)

<br />

Response Headers:

API-KEY-MAX-LIMIT: Indicates the maximum allowed request limit for your API key (per minute).
API-KEY-USE-LIMIT: Shows the current usage count of your API key (requests made in the current time period).


---


#### 🔍 Endpoint Overview

CoinGlass API provides a rich set of endpoints that cover a wide range of crypto market data, including Futures, Spot, Options, ETF, On-Chain, and Index data. Below is a categorized overview of all available endpoints to help you navigate and integrate efficiently.

| Endpoints                                                     | Description                          |
| :------------------------------------------------------------ | :----------------------------------- |
| **Market**                                                    |                                      |
| /futures/supported-coins                                      | Get supported futures coins          |
| /futures/supported-exchange-pairs                             | Get supported exchanges and pairs    |
| /api/futures/pairs-markets                                    | Futures pair markets                 |
| /api/futures/coins-markets                                    | Futures coin markets                 |
| /futures/price-change-list                                    | Price change list                    |
| /api/price/ohlc-history                                       | Price OHLC history                   |
| **Open Interest**                                             |                                      |
| /api/futures/openInterest/ohlc-history                        | Open interest OHLC history           |
| /api/futures/openInterest/ohlc-aggregated-history             | Aggregated OI OHLC history           |
| /api/futures/openInterest/ohlc-aggregated-stablecoin          | Aggregated stablecoin OI OHLC        |
| /api/futures/openInterest/ohlc-aggregated-coin-margin-history | Aggregated coin margin OI OHLC       |
| /api/futures/openInterest/exchange-list                       | OI by exchange list                  |
| /api/futures/openInterest/exchange-history-chart              | OI chart by exchange                 |
| **Funding Rate**                                              |                                      |
| /api/futures/fundingRate/ohlc-history                         | Funding rate OHLC history            |
| /api/futures/fundingRate/oi-weight-ohlc-history               | OI-weighted funding rate OHLC        |
| /api/futures/fundingRate/vol-weight-ohlc-history              | Volume-weighted funding rate OHLC    |
| /api/futures/fundingRate/exchange-list                        | Funding rate by exchange list        |
| /api/futures/fundingRate/accumulated-exchange-list            | Cumulative funding rate list         |
| /api/futures/fundingRate/arbitrage                            | Funding arbitrage opportunities      |
| **Long/Short Ratio**                                          |                                      |
| /api/futures/global-long-short-account-ratio/history          | Global long/short account ratio      |
| /api/futures/top-long-short-account-ratio/history             | Top trader long/short ratio          |
| /api/futures/top-long-short-position-ratio/history            | Top trader position ratio            |
| /api/futures/taker-buy-sell-volume/exchange-list              | Exchange Taker Buy/Sell Ratio        |
| **Liquidation**                                               |                                      |
| /api/futures/liquidation/history                              | Pair Liquidation History             |
| /api/futures/liquidation/aggregated-history                   | Coin Liquidation History             |
| /api/futures/liquidation/coin-list                            | Liquidation Coin List                |
| /api/futures/liquidation/exchange-list                        | Liquidation Exchange List            |
| /api/futures/liquidation/order                                | Liquidation Order                    |
| /api/futures/liquidation/heatmap/model1                       | Pair Liquidation Heatmap Model1      |
| /api/futures/liquidation/heatmap/model2                       | Pair Liquidation Heatmap Model2      |
| /api/futures/liquidation/heatmap/model3                       | Pair Liquidation Heatmap Model3      |
| /api/futures/liquidation/aggregated-heatmap/model1            | Coin Liquidation Heatmap Model1      |
| /api/futures/liquidation/aggregated-heatmap/model2            | Coin Liquidation Heatmap Model2      |
| /api/futures/liquidation/aggregated-heatmap/model3            | Coin Liquidation Heatmap Model3      |
| /api/futures/liquidation/map                                  | Pair Liquidation Map                 |
| /api/futures/liquidation/aggregated-map                       | Coin Liquidation Map                 |
| **Order Book**                                                |                                      |
| /api/futures/orderbook/ask-bids-history                       | Pair Orderbook Bid\&Ask(±range)      |
| /api/futures/orderbook/aggregated-ask-bids-history            | Coin Orderbook Bid\&Ask(±range)      |
| /api/futures/orderbook/history                                | Orderbook Heatmap                    |
| /api/futures/orderbook/large-limit-order                      | Large Orderbook                      |
| /api/futures/orderbook/large-limit-order-history              | Large Orderbook History              |
| **Whale Postions**                                            |                                      |
| /api/hyperliquid/whale-alert                                  | Hyperliquid Whale Alert              |
| /api/hyperliquid/whale-position                               | Hyperliquid Whale Position           |
| **Taker Buy/Sell**                                            |                                      |
| /api/futures/taker-buy-sell-volume/history                    | Pair Taker Buy/Sell History          |
| /api/futures/aggregated-taker-buy-sell-volume/history         | Coin Taker Buy/Sell History          |
| **Spots**                                                     |                                      |
| /api/spot/supported-coins                                     | Supported Coins                      |
| /api/spot/supported-exchange-pairs                            | Suported Exchange and Pairs          |
| /api/spot/coins-markets                                       | Coins Markets                        |
| /api/spot/pairs-markets                                       | Pairs Markets                        |
| /api/spot/price/history                                       | Price OHLC History                   |
| **Order Book**                                                |                                      |
| /api/spot/orderbook/ask-bids-history                          | Pair Orderbook Bid\&Ask(±range)      |
| /api/spot/orderbook/aggregated-ask-bids-history               | Coin Orderbook Bid\&Ask(±range)      |
| /api/spot/orderbook/history                                   | Orderbook Heatmap                    |
| /api/spot/orderbook/large-limit-order                         | Large Orderbook                      |
| /api/spot/orderbook/large-limit-order-history                 | Large Orderbook History              |
| **Taker Buy/Sell**                                            |                                      |
| /api/spot/taker-buy-sell-volume/history                       | Pair Taker Buy/Sell History          |
| /api/spot/aggregated-taker-buy-sell-volume/history            | Coin Taker Buy/Sell History          |
| **Options**                                                   |                                      |
| /api/option/max-pain                                          | Option Max Pain                      |
| /api/option/info                                              | Options Info                         |
| /api/option/exchange-oi-history                               | Exchange Open Interest History       |
| /api/option/exchange-vol-history                              | Exchange Volume History              |
| **On-Chain**                                                  |                                      |
| /api/exchange/assets                                          | Exchange Assets                      |
| /api/exchange/balance/list                                    | Exchange Balance List                |
| /api/exchange/balance/chart                                   | Exchange Balance Chart               |
| /api/exchange/chain/tx/list                                   | Exchange On-chain Transfers (ERC-20) |
| **ETF**                                                       |                                      |
| /api/etf/bitcoin/list                                         | Bitcoin ETF List                     |
| /api/hk-etf/bitcoin/flow-history                              | Hong Kong ETF Flows History          |
| /api/etf/bitcoin/net-assets/history                           | ETF NetAssets History                |
| /api/etf/bitcoin/flow-history                                 | ETF Flows History                    |
| /api/etf/bitcoin/premium-discount/history                     | ETF Premium/Discount History         |
| /api/etf/bitcoin/history                                      | ETF History                          |
| /api/etf/bitcoin/price/history                                | ETF Price History                    |
| /api/etf/bitcoin/detail                                       | ETF Detail                           |
| /api/etf/ethereum/net-assets-history                          | ETF NetAssets History                |
| /api/etf/ethereum/list                                        | Ethereum ETF List                    |
| /api/etf/ethereum/flow-history                                | ETF Flows History                    |
| /api/grayscale/holdings-list                                  | Holdings List                        |
| /api/grayscale/premium-history                                | Premium History                      |
| **Indic**                                                     |                                      |
| /api/futures/rsi/list                                         | RSI List                             |
| /api/futures/basis/history                                    | Futures Basis                        |
| /api/coinbase-premium-index                                   | Coinbase Premium Index               |
| /api/bitfinex-margin-long-short                               | Bitfinex Margin Long/Short           |
| /api/index/ahr999                                             | AHR999                               |
| /api/index/puell-multiple                                     | Puell-Multiple                       |
| /api/index/stock-flow                                         | Stock-to-Flow Model                  |
| /api/index/pi-cycle-indicator                                 | Pi Cycle Top Indicator               |
| /api/index/golden-ratio-multiplier                            | Golden-Ratio-Multiplier              |
| /api/index/bitcoin/profitable-days                            | Bitcoin Profitable Days              |
| /api/index/bitcoin/rainbow-chart                              | Bitcoin-Rainbow-Chart                |
| /api/index/fear-greed-history                                 | Crypto Fear & Greed Index            |
| /api/index/stableCoin-marketCap-history                       | StableCoin MarketCap History         |
| /api/index/bitcoin/bubble-index                               | Bitcoin Bubble Index                 |
| /api/bull-market-peak-indicator                               | Bull Market Peak Indicators          |
| /api/index/2-year-ma-multiplier                               | Tow Year Ma Multiplier               |
| /api/index/200-week-moving-average-heatmap                    | 200-Week Moving Avg Heatmap          |
| /api/borrow-interest-rate/history                             | Borrow Interest Rate                 |

<br />

<br />

&#x9;

<br />

&#x9;

<br />

&#x9;


---


#### 📝 Change Log

Stay up to date with the latest updates, improvements, and changes to the CoinGlass API. We are continuously improving our services to provide better data accuracy, reliability, and developer experience.

<br />

<br />

##### 2026-01-22

**New endpoints：**

[Average True Range](https://docs.coinglass.com/reference/futures-indicators-avg-true-range)

<br />

<br />

##### 2026-01-08

**New endpoints：**

[Futures Coin NetFlow](https://docs.coinglass.com/reference/futures-netflow-list)

[Spot Coin NetFlow](https://docs.coinglass.com/reference/spot-netflow-list)

<br />

##### 2025-12-25

**New endpoints：**

[Hyperliquid Wallet Positions Distribution](https://docs.coinglass.com/reference/hyperliquid-wallet-position-distribution)

[Hyperliquid Wallet PNL Distribution](https://docs.coinglass.com/reference/hyperliquid-wallet-pnl-distribution)

[Futures vs Spot Volume Ratio](https://docs.coinglass.com/reference/futures-spot-volume-ratio)

<br />

##### 2025-12-16

**New endpoints：**

[Futures Cumulative Volume Delta (CVD)](https://docs.coinglass.com/update/reference/futures-cvd-history)

[Futures Aggregated Cumulative Volume Delta (CVD)](https://docs.coinglass.com/update/reference/futures-aggregated-cvd-history)

[Spot Cumulative Volume Delta (CVD)](https://docs.coinglass.com/update/reference/spot-cvd-history)

[Spot Aggregated Cumulative Volume Delta (CVD)](https://docs.coinglass.com/update/reference/spot-aggregated-cvd-history)

[Hyperliquid User Position](https://docs.coinglass.com/update/reference/hyperliquid-user-position)

<br />

<br />

##### 2025-12-09

**New endpoints：**

[Token Unlock List](https://docs.coinglass.com/reference/coin-unlock-list)

[Token Vesting](https://docs.coinglass.com/reference/token-vesting)

<br />

##### 2025-11-26

**New endpoints：**

[Solana ETF Flows History](https://docs.coinglass.com/reference/solana-etf-flows-history)

[XRP ETF Flows History](https://docs.coinglass.com/reference/xrp-etf-flows-history)

<br />

##### 2025-11-12

**New endpoints：**

[Pair RSI](https://docs.coinglass.com/update/reference/futures-indicators-rsi)

/api/futures/indicators/rsi

[Moving Average (MA)](https://docs.coinglass.com/update/reference/futures-indicators-ma)

/api/futures/indicators/ma

[Exponential Moving Average (EMA)](https://docs.coinglass.com/update/reference/futures-indicators-ema)

/api/futures/indicators/ema

[Bollinger Bands (BOLL)](https://docs.coinglass.com/update/reference/futures-indicators-boll)

/api/futures/indicators/boll

[Moving Average Convergence Divergence (MACD)](https://docs.coinglass.com/update/reference/futures-indicators-macd)

/api/futures/indicators/macd

<br />

##### 2025-11-07

**New endpoints：**

[Crypto News](https://docs.coinglass.com/v4.0-zh/update/reference/article-list)

/api/article/list

<br />

<br />

##### 2025-10-31

<br />

**New endpoints：**

[Liquidation Max Pain](https://docs.coinglass.com/reference/liquidation-max-pain)

/api/futures/liquidation/max-pain

<br />

[Whale Transfer](https://docs.coinglass.com/update/reference/whale-transfer)

/api/chain/whale-transfer

<br />

##### 2025-10-30

**Remark**：In this update, we’ve added support for the following exchanges: Aster, Lighter, EdgeX, Drift, Paradex, Extended, and ApeX Omni.

**New endpoints：**

[Supported Exchange](https://docs.coinglass.com/reference/supported-exchanges)

/api/futures/supported-exchanges

<br />

<br />

<br />

##### 2025-3-13

**New endpoints：**

<br />

[Hyperliquid Whale Alert](https://docs.coinglass.com/reference/hyperliquid-whale-alert)

/api/hyperliquid/whale-alert

<br />

[Hyperliquid Whale Position](https://docs.coinglass.com/reference/hyperliquid-whale-position)

/api/hyperliquid/whale-position

<br />

<br />

<br />

##### 2024-10-14

**New endpoints：**

[Futures Trade Order](https://docs.coinglass.com/reference/futures-trade-order)

/futures-trade-order

<br />

<br />

##### 2024-10-10

**New endpoints：**

[Exchange On-chain Transfers](https://docs.coinglass.com/reference/exchange-onchain-transfers)

/exchange-onchain-transfers

<br />

<br />

##### 2024-9-29

**New endpoints：**

[Price OHLC History](https://docs.coinglass.com/reference/price-ohlc-history)

/price-ohlc-history

<br />

[ETF NetAssets History](https://docs.coinglass.com/reference/bitcoin-etf-netassets-history)

/bitcoin-etf-netassets-history

<br />

##### 2024-9-05

**New endpoints：**

[Liquidation Order - WebSocket](https://docs.coinglass.com/reference/ws-liquidation-order)

Channel: liquidationOrders

<br />

##### 2024-8-14

**New endpoints：**

[Orderbook Heatmap](https://docs.coinglass.com/reference/orderbook-heatmap)

/api/orderbook/history

<br />

[Large Orderbook](https://docs.coinglass.com/reference/large-orderbook)

/api/orderbook/large-limit-order

<br />

[Large Orderbook History](https://docs.coinglass.com/reference/large-orderbook-history)

/api/orderbook/large-limit-order-history

<br />

<br />

##### 2024-8-2

**New endpoints：**

[Bitcoin ETF List](https://docs.coinglass.com/reference/bitcoin-etfs)

•/api/bitcoin/etf/list

<br />

[Hong Kong ETF Flows History](https://docs.coinglass.com/reference/hong-kong-bitcoin-etf-flow-history)

•/api/bitcoin/hk/etf/flow-history

<br />

[Bitcoin ETF Flows History](https://docs.coinglass.com/reference/etf-flows-history)

•/api/bitcoin/etf/flow-history

<br />

[Ethereum ETF List](https://docs.coinglass.com/reference/ethereum-etf-list)

•/api/ethereum/etf/list

<br />

[Ethereum ETF Flows History](https://docs.coinglass.com/reference/ethereum-etf-flows-history)

•/api/ethereum/etf/flow-history

<br />

##### 2024-5-11

**New endpoints：**

[Futures OrderBook Bid\&Ask](https://docs.coinglass.com/reference/futures-orderbook-history)

• /api/futures/orderbook/history

<br />

[Futures Aggregated OrderBook Bid\&Ask](https://docs.coinglass.com/reference/futures-aggregated-orderbook-history)

• /api/futures/orderbook/aggregated-history

<br />

[Futures RSI List](https://docs.coinglass.com/reference/futures-rsi-list)

• /api/futures/rsi/list

<br />

[Spot Taker Buy/Sell History](https://docs.coinglass.com/reference/spot-taker-buysell-ratio-history)

• /api/spot/takerBuySellVolume/history

<br />

[Spot Aggregated Taker Buy/Sell History](https://docs.coinglass.com/reference/spot-aggregated-taker-buysell-history)

• /api/spot/aggregatedTakerBuySellVolume/history

<br />

[Spot OrderBook Bid\&Ask](https://docs.coinglass.com/reference/spot-orderbook-history)

• /api/spot/orderbook/history

<br />

[Spot Aggregated OrderBook Bid\&Ask](https://docs.coinglass.com/reference/spot-aggregated-history)

• /api/spot/orderbook/aggregated-history

<br />

[Spot Coins Markets](https://docs.coinglass.com/reference/spot-coins-markets)

• /api/spot/coins-markets

<br />

[Spot Pairs Markets](https://docs.coinglass.com/reference/spot-pairs-markets)

• /api/spot/pairs-markets


---


#### Supported Coins

This endpoint allows you to query all the supported coins on CoinGlass

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

###### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
      "BTC",
      "ETH",
      "SOL",
      "XRP",
      ...
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/supported-coins": {
      "get": {
        "summary": "Supported Coins",
        "description": "Check the supported coins in this API documentation",
        "operationId": "coins",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n      \"BTC\",\n      \"ETH\",\n      \"SOL\",\n      \"XRP\",\n      ...\n  ]\n}"
                  }
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {}
          }
        },
        "deprecated": false,
        "x-readme": {
          "code-samples": [
            {
              "language": "text",
              "code": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    \"BTC\",\n    \"ETH\",\n    \"SOL\",\n    \"XRP\",\n    \"BNB\",\n    \"DOGE\",\n    \"1000PEPE\",\n    \"1000BONK\",\n    \"BCH\",\n    \"DOT\",\n    \"LTC\"...."
            }
          ],
          "samples-languages": [
            "text"
          ]
        },
        "parameters": [],
        "security": [
          {
            "sec0": []
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Supported Exchanges

This endpoint allows you to query all the supported exchanges on CoinGlass

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

###### Response Data

```json
{
  "code": "0",
  "data": [
    "OKX",
    "Binance",
    "HTX",
    "Bitmex",
    "Bitfinex",
    "Bybit",
    "Deribit",
    "Gate",
    "Kraken",
    "KuCoin",
    "CME",
    "Bitget",
    "dYdX",
    "CoinEx",
    "BingX",
    "Coinbase",
    "Gemini",
    "Crypto.com",
    "Hyperliquid",
    "Bitunix",
    "MEXC",
    "WhiteBIT",
    "Aster",
    "Lighter",
    "EdgeX",
    "Drift",
    "Paradex",
    "Extended",
    "ApeX Omni"
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/supported-exchanges": {
      "get": {
        "description": "",
        "operationId": "get_apifuturessupported-exchanges",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Supported Exchange and Pairs

Check the supported exchange and trading pairs in the API documentation

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "Binance": [ // exchange name
      {
        "instrument_id": "BTCUSD_PERP",// futures pair
        "base_asset": "BTC",// base asset
        "quote_asset": "USD"// quote asset
      },
      {
        "instrument_id": "BTCUSD_250627",
        "base_asset": "BTC",
        "quote_asset": "USD"
      },
      ....
      ],
    "Bitget": [
      {
        "instrument_id": "BTCUSDT_UMCBL",
        "base_asset": "BTC",
        "quote_asset": "USDT"
      },
      {
        "instrument_id": "ETHUSDT_UMCBL",
        "base_asset": "ETH",
        "quote_asset": "USDT"
      },
      ...
      ]
      ...
   }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/supported-exchange-pairs": {
      "get": {
        "summary": "Suported Exchange and Pairs",
        "description": "Check the supported exchange and trading pairs in the API documentation",
        "operationId": "instruments",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"Binance\": [ // exchange name\n      {\n        \"instrument_id\": \"BTCUSD_PERP\",// futures pair\n        \"base_asset\": \"BTC\",// base asset\n        \"quote_asset\": \"USD\"// quote asset\n      },\n      {\n        \"instrument_id\": \"BTCUSD_250627\",\n        \"base_asset\": \"BTC\",\n        \"quote_asset\": \"USD\"\n      },\n      ....\n      ],\n    \"Bitget\": [\n      {\n        \"instrument_id\": \"BTCUSDT_UMCBL\",\n        \"base_asset\": \"BTC\",\n        \"quote_asset\": \"USDT\"\n      },\n      {\n        \"instrument_id\": \"ETHUSDT_UMCBL\",\n        \"base_asset\": \"ETH\",\n        \"quote_asset\": \"USDT\"\n      },\n      ...\n      ]\n      ...\n   }\n}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {}
          }
        },
        "deprecated": false,
        "x-readme": {
          "code-samples": [
            {
              "language": "text",
              "code": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"Binance\": [\n      {\n        \"instrumentId\": \"BTCUSD_PERP\",\n        \"baseAsset\": \"BTC\",\n        \"quoteAsset\": \"USD\"\n      },\n      {\n        \"instrumentId\": \"BTCUSD_240927\",\n        \"baseAsset\": \"BTC\",\n        \"quoteAsset\": \"USD\"\n      }..."
            }
          ],
          "samples-languages": [
            "text"
          ]
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string"
            },
            "description": "Filters the results to return only trading pairs from the specified exchange."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coins Markets

This endpoint provides performance-related metrics for all available futures coins

<TitleSetter title="Get Futures Coins Markets Data | CoinGlass API" />

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",  
  "msg": "success",  
  "data": [
    {
      "symbol": "BTC",  // Cryptocurrency symbol
      "current_price": 84773.6,  // Current price (in USD)
      "avg_funding_rate_by_oi": 0.00196,  // Average funding rate weighted by open interest
      "avg_funding_rate_by_vol": 0.002647,  // Average funding rate weighted by volume
      "market_cap_usd": 1683310500117.051,  // Market capitalization (in USD)
      "open_interest_market_cap_ratio": 0.0327,  // Ratio of open interest to market capitalization
      "open_interest_usd": 55002072334.9376,  // Open interest (in USD)
      "open_interest_quantity": 648525.0328,  // Open interest quantity (number of contracts)
      "open_interest_volume_ratio": 0.7936,  // Ratio of open interest to volume
      "price_change_percent_5m": -0.02,  // Price change percentage in the last 5 minutes
      "price_change_percent_15m": 0.06,  // Price change percentage in the last 15 minutes
      "price_change_percent_30m": 0.03,  // Price change percentage in the last 30 minutes
      "price_change_percent_1h": -0.1,  // Price change percentage in the last 1 hour
      "price_change_percent_4h": -0.15,  // Price change percentage in the last 4 hours
      "price_change_percent_12h": 0.15,  // Price change percentage in the last 12 hours
      "price_change_percent_24h": 1.06,  // Price change percentage in the last 24 hours
      "open_interest_change_percent_5m": 0,  // Open interest change percentage in the last 5 minutes
      "open_interest_change_percent_15m": 0.04,  // Open interest change percentage in the last 15 minutes
      "open_interest_change_percent_30m": 0,  // Open interest change percentage in the last 30 minutes
      "open_interest_change_percent_1h": -0.01,  // Open interest change percentage in the last 1 hour
      "open_interest_change_percent_4h": 0.17,  // Open interest change percentage in the last 4 hours
      "open_interest_change_percent_24h": 4.58,  // Open interest change percentage in the last 24 hours
      "volume_change_percent_5m": -0.03,  // Volume change percentage in the last 5 minutes
      "volume_change_percent_15m": -0.73,  // Volume change percentage in the last 15 minutes
      "volume_change_percent_30m": -1.13,  // Volume change percentage in the last 30 minutes
      "volume_change_percent_1h": -2.33,  // Volume change percentage in the last 1 hour
      "volume_change_percent_4h": -5.83,  // Volume change percentage in the last 4 hours
      "volume_change_percent_24h": -26.38,  // Volume change percentage in the last 24 hours
      "volume_change_usd_1h": 69310404660.3795,  // Volume change in USD in the last 1 hour
      "volume_change_usd_4h": -4290959532.4414644,  // Volume change in USD in the last 4 hours
      "volume_change_usd_24h": -24835757605.82467,  // Volume change in USD in the last 24 hours
      "long_short_ratio_5m": 1.2523,  // Long/short ratio in the last 5 minutes
      "long_short_ratio_15m": 0.9928,  // Long/short ratio in the last 15 minutes
      "long_short_ratio_30m": 1.0695,  // Long/short ratio in the last 30 minutes
      "long_short_ratio_1h": 1.0068,  // Long/short ratio in the last 1 hour
      "long_short_ratio_4h": 1.0504,  // Long/short ratio in the last 4 hours
      "long_short_ratio_12h": 1.0317,  // Long/short ratio in the last 12 hours
      "long_short_ratio_24h": 1.0313,  // Long/short ratio in the last 24 hours
      "liquidation_usd_1h": 33621.85192,  // Total liquidation amount in USD in the last 1 hour
      "long_liquidation_usd_1h": 22178.4681,  // Long liquidation amount in USD in the last 1 hour
      "short_liquidation_usd_1h": 11443.38382,  // Short liquidation amount in USD in the last 1 hour
      "liquidation_usd_4h": 222210.47117,  // Total liquidation amount in USD in the last 4 hours
      "long_liquidation_usd_4h": 179415.77249,  // Long liquidation amount in USD in the last 4 hours
      "short_liquidation_usd_4h": 42794.69868,  // Short liquidation amount in USD in the last 4 hours
      "liquidation_usd_12h": 11895453.392145,  // Total liquidation amount in USD in the last 12 hours
      "long_liquidation_usd_12h": 10223351.23772,  // Long liquidation amount in USD in the last 12 hours
      "short_liquidation_usd_12h": 1672102.154425,  // Short liquidation amount in USD in the last 12 hours
      "liquidation_usd_24h": 27519292.973646,  // Total liquidation amount in USD in the last 24 hours
      "long_liquidation_usd_24h": 17793322.595016,  // Long liquidation amount in USD in the last 24 hours
      "short_liquidation_usd_24h": 9725970.37863  // Short liquidation amount in USD in the last 24 hours
    },
    {
      "symbol": "ETH",  // Cryptocurrency symbol
      "current_price": 1582.55,  // Current price (in USD)
      "avg_funding_rate_by_oi": 0.001631,  // Average funding rate weighted by open interest
      "avg_funding_rate_by_vol": -0.000601,  // Average funding rate weighted by volume
      "market_cap_usd": 190821695398.62064,  // Market capitalization (in USD)
      "open_interest_market_cap_ratio": 0.0925,  // Ratio of open interest to market capitalization
      "open_interest_usd": 17657693967.0459,  // Open interest (in USD)
      "open_interest_quantity": 11160428.5065,  // Open interest quantity (number of contracts)
      "open_interest_volume_ratio": 0.5398,  // Ratio of open interest to volume
      "price_change_percent_5m": 0.07,  // Price change percentage in the last 5 minutes
      "price_change_percent_15m": 0.25,  // Price change percentage in the last 15 minutes
      "price_change_percent_30m": 0.07,  // Price change percentage in the last 30 minutes
      "price_change_percent_1h": -0.11,  // Price change percentage in the last 1 hour
      "price_change_percent_4h": -0.05,  // Price change percentage in the last 4 hours
      "price_change_percent_12h": -0.02,  // Price change percentage in the last 12 hours
      "price_change_percent_24h": 0.16  // Price change percentage in the last 24 hours
      // ... subsequent fields follow in a similar manner
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/coins-markets": {
      "get": {
        "summary": "Coins Markets",
        "description": "This API retrieves performance-related information for all available coins",
        "operationId": "coins-markets",
        "parameters": [
          {
            "name": "exchange_list",
            "in": "query",
            "required": false,
            "description": "Comma-separated exchange names (e.g., \"binance, okx, bybit\"). Retrieve supported exchanges via the 'supported-exchange-pairs' API.",
            "schema": {
              "type": "string",
              "default": "Binance,OKX"
            }
          },
          {
            "name": "per_page",
            "in": "query",
            "required": false,
            "description": "Number of results per page.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "page",
            "in": "query",
            "required": false,
            "description": "Page number for pagination, default: 1.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "1"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": ""
                  },
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",  \n  \"msg\": \"success\",  \n  \"data\": [\n    {\n      \"symbol\": \"BTC\",  // Cryptocurrency symbol\n      \"current_price\": 84773.6,  // Current price (in USD)\n      \"avg_funding_rate_by_oi\": 0.00196,  // Average funding rate weighted by open interest\n      \"avg_funding_rate_by_vol\": 0.002647,  // Average funding rate weighted by volume\n      \"market_cap_usd\": 1683310500117.051,  // Market capitalization (in USD)\n      \"open_interest_market_cap_ratio\": 0.0327,  // Ratio of open interest to market capitalization\n      \"open_interest_usd\": 55002072334.9376,  // Open interest (in USD)\n      \"open_interest_quantity\": 648525.0328,  // Open interest quantity (number of contracts)\n      \"open_interest_volume_ratio\": 0.7936,  // Ratio of open interest to volume\n      \"price_change_percent_5m\": -0.02,  // Price change percentage in the last 5 minutes\n      \"price_change_percent_15m\": 0.06,  // Price change percentage in the last 15 minutes\n      \"price_change_percent_30m\": 0.03,  // Price change percentage in the last 30 minutes\n      \"price_change_percent_1h\": -0.1,  // Price change percentage in the last 1 hour\n      \"price_change_percent_4h\": -0.15,  // Price change percentage in the last 4 hours\n      \"price_change_percent_12h\": 0.15,  // Price change percentage in the last 12 hours\n      \"price_change_percent_24h\": 1.06,  // Price change percentage in the last 24 hours\n      \"open_interest_change_percent_5m\": 0,  // Open interest change percentage in the last 5 minutes\n      \"open_interest_change_percent_15m\": 0.04,  // Open interest change percentage in the last 15 minutes\n      \"open_interest_change_percent_30m\": 0,  // Open interest change percentage in the last 30 minutes\n      \"open_interest_change_percent_1h\": -0.01,  // Open interest change percentage in the last 1 hour\n      \"open_interest_change_percent_4h\": 0.17,  // Open interest change percentage in the last 4 hours\n      \"open_interest_change_percent_24h\": 4.58,  // Open interest change percentage in the last 24 hours\n      \"volume_change_percent_5m\": -0.03,  // Volume change percentage in the last 5 minutes\n      \"volume_change_percent_15m\": -0.73,  // Volume change percentage in the last 15 minutes\n      \"volume_change_percent_30m\": -1.13,  // Volume change percentage in the last 30 minutes\n      \"volume_change_percent_1h\": -2.33,  // Volume change percentage in the last 1 hour\n      \"volume_change_percent_4h\": -5.83,  // Volume change percentage in the last 4 hours\n      \"volume_change_percent_24h\": -26.38,  // Volume change percentage in the last 24 hours\n      \"volume_change_usd_1h\": 69310404660.3795,  // Volume change in USD in the last 1 hour\n      \"volume_change_usd_4h\": -4290959532.4414644,  // Volume change in USD in the last 4 hours\n      \"volume_change_usd_24h\": -24835757605.82467,  // Volume change in USD in the last 24 hours\n      \"long_short_ratio_5m\": 1.2523,  // Long/short ratio in the last 5 minutes\n      \"long_short_ratio_15m\": 0.9928,  // Long/short ratio in the last 15 minutes\n      \"long_short_ratio_30m\": 1.0695,  // Long/short ratio in the last 30 minutes\n      \"long_short_ratio_1h\": 1.0068,  // Long/short ratio in the last 1 hour\n      \"long_short_ratio_4h\": 1.0504,  // Long/short ratio in the last 4 hours\n      \"long_short_ratio_12h\": 1.0317,  // Long/short ratio in the last 12 hours\n      \"long_short_ratio_24h\": 1.0313,  // Long/short ratio in the last 24 hours\n      \"liquidation_usd_1h\": 33621.85192,  // Total liquidation amount in USD in the last 1 hour\n      \"long_liquidation_usd_1h\": 22178.4681,  // Long liquidation amount in USD in the last 1 hour\n      \"short_liquidation_usd_1h\": 11443.38382,  // Short liquidation amount in USD in the last 1 hour\n      \"liquidation_usd_4h\": 222210.47117,  // Total liquidation amount in USD in the last 4 hours\n      \"long_liquidation_usd_4h\": 179415.77249,  // Long liquidation amount in USD in the last 4 hours\n      \"short_liquidation_usd_4h\": 42794.69868,  // Short liquidation amount in USD in the last 4 hours\n      \"liquidation_usd_12h\": 11895453.392145,  // Total liquidation amount in USD in the last 12 hours\n      \"long_liquidation_usd_12h\": 10223351.23772,  // Long liquidation amount in USD in the last 12 hours\n      \"short_liquidation_usd_12h\": 1672102.154425,  // Short liquidation amount in USD in the last 12 hours\n      \"liquidation_usd_24h\": 27519292.973646,  // Total liquidation amount in USD in the last 24 hours\n      \"long_liquidation_usd_24h\": 17793322.595016,  // Long liquidation amount in USD in the last 24 hours\n      \"short_liquidation_usd_24h\": 9725970.37863  // Short liquidation amount in USD in the last 24 hours\n    },\n    {\n      \"symbol\": \"ETH\",  // Cryptocurrency symbol\n      \"current_price\": 1582.55,  // Current price (in USD)\n      \"avg_funding_rate_by_oi\": 0.001631,  // Average funding rate weighted by open interest\n      \"avg_funding_rate_by_vol\": -0.000601,  // Average funding rate weighted by volume\n      \"market_cap_usd\": 190821695398.62064,  // Market capitalization (in USD)\n      \"open_interest_market_cap_ratio\": 0.0925,  // Ratio of open interest to market capitalization\n      \"open_interest_usd\": 17657693967.0459,  // Open interest (in USD)\n      \"open_interest_quantity\": 11160428.5065,  // Open interest quantity (number of contracts)\n      \"open_interest_volume_ratio\": 0.5398,  // Ratio of open interest to volume\n      \"price_change_percent_5m\": 0.07,  // Price change percentage in the last 5 minutes\n      \"price_change_percent_15m\": 0.25,  // Price change percentage in the last 15 minutes\n      \"price_change_percent_30m\": 0.07,  // Price change percentage in the last 30 minutes\n      \"price_change_percent_1h\": -0.11,  // Price change percentage in the last 1 hour\n      \"price_change_percent_4h\": -0.05,  // Price change percentage in the last 4 hours\n      \"price_change_percent_12h\": -0.02,  // Price change percentage in the last 12 hours\n      \"price_change_percent_24h\": 0.16  // Price change percentage in the last 24 hours\n      // ... subsequent fields follow in a similar manner\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false,
        "security": [
          {
            "sec0": []
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pairs Markets

This endpoint provides performance-related metrics for all available futures trading pairs

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "instrument_id": "BTCUSDT", // Futures trading pair
      "exchange_name": "Binance", // Exchange name
      "symbol": "BTC/USDT", // Trading pair symbol

      "current_price": 84604.3, // Current price
      "index_price": 84646.66222222, // Index price
      "price_change_percent_24h": 0.67, // 24h price change (%)

      "volume_usd": 11317580109.5041, // 24h trading volume (USD)
      "volume_usd_change_percent_24h": -32.13, // 24h volume change (%)

      "long_volume_usd": 5800829746.047, // Long trade volume (USD)
      "short_volume_usd": 5516750363.4571, // Short trade volume (USD)
      "long_volume_quantity": 1130850, // Number of long trades
      "short_volume_quantity": 1162710, // Number of short trades

      "open_interest_quantity": 77881.234, // Open interest quantity (contracts)
      "open_interest_usd": 6589095073.8296, // Open interest value (USD)
      "open_interest_change_percent_24h": 1.9, // 24h open interest change (%)

      "long_liquidation_usd_24h": 3654182.12, // Long liquidations in past 24h (USD)
      "short_liquidation_usd_24h": 4099047.79, // Short liquidations in past 24h (USD)

      "funding_rate": 0.002007, // Current funding rate
      "next_funding_time": 1744963200000, // Next funding time (timestamp)

      "open_interest_volume_radio": 0.5822, // Open interest to volume ratio
      "oi_vol_ratio_change_percent_24h": 50.13 // 24h ratio change (%)
    },
    {
      "instrument_id": "BTC_USDT", // Futures trading pair
      "exchange_name": "Gate.io", // Exchange name
      "symbol": "BTC/USDT", // Trading pair symbol

      "current_price": 84616.3, // Current price
      "index_price": 84643.36, // Index price
      "price_change_percent_24h": 0.69, // 24h price change (%)

      "volume_usd": 1711484049.255, // 24h trading volume (USD)
      "volume_usd_change_percent_24h": -67.03, // 24h volume change (%)

      "long_volume_usd": 870432407.5966, // Long trade volume (USD)
      "short_volume_usd": 841051641.6584, // Short trade volume (USD)
      "long_volume_quantity": 210027, // Number of long trades
      "short_volume_quantity": 218777, // Number of short trades

      "open_interest_quantity": 69477.278, // Open interest quantity (contracts)
      "open_interest_usd": 5878785139.331, // Open interest value (USD)
      "open_interest_change_percent_24h": 3.82, // 24h open interest change (%)

      "long_liquidation_usd_24h": 1502896.68, // Long liquidations in past 24h (USD)
      "short_liquidation_usd_24h": 1037959.7, // Short liquidations in past 24h (USD)

      "funding_rate": 0.0022, // Current funding rate

      "open_interest_volume_radio": 3.4349, // Open interest to volume ratio
      "oi_vol_ratio_change_percent_24h": 214.93 // 24h ratio change (%)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/pairs-markets": {
      "get": {
        "summary": "Pairs Markets",
        "description": "This API retrieves performance-related information for all available coins",
        "operationId": "pairs-markets",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC).Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": ""
                  },
                  "Success": {
                    "summary": "Success",
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"instrument_id\": \"BTCUSDT\", // Futures trading pair\n      \"exchange_name\": \"Binance\", // Exchange name\n      \"symbol\": \"BTC/USDT\", // Trading pair symbol\n\n      \"current_price\": 84604.3, // Current price\n      \"index_price\": 84646.66222222, // Index price\n      \"price_change_percent_24h\": 0.67, // 24h price change (%)\n\n      \"volume_usd\": 11317580109.5041, // 24h trading volume (USD)\n      \"volume_usd_change_percent_24h\": -32.13, // 24h volume change (%)\n\n      \"long_volume_usd\": 5800829746.047, // Long trade volume (USD)\n      \"short_volume_usd\": 5516750363.4571, // Short trade volume (USD)\n      \"long_volume_quantity\": 1130850, // Number of long trades\n      \"short_volume_quantity\": 1162710, // Number of short trades\n\n      \"open_interest_quantity\": 77881.234, // Open interest quantity (contracts)\n      \"open_interest_usd\": 6589095073.8296, // Open interest value (USD)\n      \"open_interest_change_percent_24h\": 1.9, // 24h open interest change (%)\n\n      \"long_liquidation_usd_24h\": 3654182.12, // Long liquidations in past 24h (USD)\n      \"short_liquidation_usd_24h\": 4099047.79, // Short liquidations in past 24h (USD)\n\n      \"funding_rate\": 0.002007, // Current funding rate\n      \"next_funding_time\": 1744963200000, // Next funding time (timestamp)\n\n      \"open_interest_volume_radio\": 0.5822, // Open interest to volume ratio\n      \"oi_vol_ratio_change_percent_24h\": 50.13 // 24h ratio change (%)\n    },\n    {\n      \"instrument_id\": \"BTC_USDT\", // Futures trading pair\n      \"exchange_name\": \"Gate.io\", // Exchange name\n      \"symbol\": \"BTC/USDT\", // Trading pair symbol\n\n      \"current_price\": 84616.3, // Current price\n      \"index_price\": 84643.36, // Index price\n      \"price_change_percent_24h\": 0.69, // 24h price change (%)\n\n      \"volume_usd\": 1711484049.255, // 24h trading volume (USD)\n      \"volume_usd_change_percent_24h\": -67.03, // 24h volume change (%)\n\n      \"long_volume_usd\": 870432407.5966, // Long trade volume (USD)\n      \"short_volume_usd\": 841051641.6584, // Short trade volume (USD)\n      \"long_volume_quantity\": 210027, // Number of long trades\n      \"short_volume_quantity\": 218777, // Number of short trades\n\n      \"open_interest_quantity\": 69477.278, // Open interest quantity (contracts)\n      \"open_interest_usd\": 5878785139.331, // Open interest value (USD)\n      \"open_interest_change_percent_24h\": 3.82, // 24h open interest change (%)\n\n      \"long_liquidation_usd_24h\": 1502896.68, // Long liquidations in past 24h (USD)\n      \"short_liquidation_usd_24h\": 1037959.7, // Short liquidations in past 24h (USD)\n\n      \"funding_rate\": 0.0022, // Current funding rate\n\n      \"open_interest_volume_radio\": 3.4349, // Open interest to volume ratio\n      \"oi_vol_ratio_change_percent_24h\": 214.93 // 24h ratio change (%)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coins Price Change

This endpoint provides percentage price changes and amplitude data for all supported coins across multiple timeframes.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "symbol": "BTC", // Symbol
      "current_price": 84518.4, // Current price

      "price_change_percent_5m": -0.04, // 5m change (%)
      "price_change_percent_15m": -0.09, // 15m change (%)
      "price_change_percent_30m": -0.11, // 30m change (%)
      "price_change_percent_1h": -0.17, // 1h change (%)
      "price_change_percent_4h": -0.54, // 4h change (%)
      "price_change_percent_12h": -0.6, // 12h change (%)
      "price_change_percent_24h": 0.24, // 24h change (%)

      "price_amplitude_percent_5m": 0.07, // 5m amplitude (%)
      "price_amplitude_percent_15m": 0.16, // 15m amplitude (%)
      "price_amplitude_percent_30m": 0.18, // 30m amplitude (%)
      "price_amplitude_percent_1h": 0.26, // 1h amplitude (%)
      "price_amplitude_percent_4h": 0.63, // 4h amplitude (%)
      "price_amplitude_percent_12h": 1.17, // 12h amplitude (%)
      "price_amplitude_percent_24h": 2.06 // 24h amplitude (%)
    },
    {
      "symbol": "ETH", // Symbol
      "current_price": 1573.45, // Current price

      "price_change_percent_5m": -0.04, // 5m change (%)
      "price_change_percent_15m": -0.34, // 15m change (%)
      "price_change_percent_30m": -0.38, // 30m change (%)
      "price_change_percent_1h": -0.54, // 1h change (%)
      "price_change_percent_4h": -0.77, // 4h change (%)
      "price_change_percent_12h": -1.99, // 12h change (%)
      "price_change_percent_24h": -1.41, // 24h change (%)

      "price_amplitude_percent_5m": 0.13, // 5m amplitude (%)
      "price_amplitude_percent_15m": 0.4, // 15m amplitude (%)
      "price_amplitude_percent_30m": 0.47, // 30m amplitude (%)
      "price_amplitude_percent_1h": 0.66, // 1h amplitude (%)
      "price_amplitude_percent_4h": 0.9, // 4h amplitude (%)
      "price_amplitude_percent_12h": 2.74, // 12h amplitude (%)
      "price_amplitude_percent_24h": 3.47 // 24h amplitude (%)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/coins-price-change": {
      "get": {
        "summary": "Coins Price Change",
        "description": "This API retrieves information about price change percentages and price amplitude percentages for all coins.",
        "operationId": "coins-price-change",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"symbol\": \"BTC\", // Symbol\n      \"current_price\": 84518.4, // Current price\n\n      \"price_change_percent_5m\": -0.04, // 5m change (%)\n      \"price_change_percent_15m\": -0.09, // 15m change (%)\n      \"price_change_percent_30m\": -0.11, // 30m change (%)\n      \"price_change_percent_1h\": -0.17, // 1h change (%)\n      \"price_change_percent_4h\": -0.54, // 4h change (%)\n      \"price_change_percent_12h\": -0.6, // 12h change (%)\n      \"price_change_percent_24h\": 0.24, // 24h change (%)\n\n      \"price_amplitude_percent_5m\": 0.07, // 5m amplitude (%)\n      \"price_amplitude_percent_15m\": 0.16, // 15m amplitude (%)\n      \"price_amplitude_percent_30m\": 0.18, // 30m amplitude (%)\n      \"price_amplitude_percent_1h\": 0.26, // 1h amplitude (%)\n      \"price_amplitude_percent_4h\": 0.63, // 4h amplitude (%)\n      \"price_amplitude_percent_12h\": 1.17, // 12h amplitude (%)\n      \"price_amplitude_percent_24h\": 2.06 // 24h amplitude (%)\n    },\n    {\n      \"symbol\": \"ETH\", // Symbol\n      \"current_price\": 1573.45, // Current price\n\n      \"price_change_percent_5m\": -0.04, // 5m change (%)\n      \"price_change_percent_15m\": -0.34, // 15m change (%)\n      \"price_change_percent_30m\": -0.38, // 30m change (%)\n      \"price_change_percent_1h\": -0.54, // 1h change (%)\n      \"price_change_percent_4h\": -0.77, // 4h change (%)\n      \"price_change_percent_12h\": -1.99, // 12h change (%)\n      \"price_change_percent_24h\": -1.41, // 24h change (%)\n\n      \"price_amplitude_percent_5m\": 0.13, // 5m amplitude (%)\n      \"price_amplitude_percent_15m\": 0.4, // 15m amplitude (%)\n      \"price_amplitude_percent_30m\": 0.47, // 30m amplitude (%)\n      \"price_amplitude_percent_1h\": 0.66, // 1h amplitude (%)\n      \"price_amplitude_percent_4h\": 0.9, // 4h amplitude (%)\n      \"price_amplitude_percent_12h\": 2.74, // 12h amplitude (%)\n      \"price_amplitude_percent_24h\": 3.47 // 24h amplitude (%)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Price History (OHLC)

This endpoint provides historical open, high, low, and close (OHLC) price data for cryptocurrencies over specified timeframes.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "time": 1745366400000,
      "open": "93404.9",
      "high": "93864.9",
      "low": "92730",
      "close": "92858.2",
      "volume_usd": "1166471854.3026"
    },
    {
      "time": 1745370000000,
      "open": "92858.2",
      "high": "93464.8",
      "low": "92552",
      "close": "92603.8",
      "volume_usd": "871812560.3437"
    },
    ...
 ]
}    
    
    
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/price/history": {
      "get": {
        "summary": "Price OHLC History",
        "description": "The API retrieves historical data of the open, high, low, and close (OHLC) prices for cryptocurrencies.",
        "operationId": "price-ohlc-history",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": " Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Check supported pairs through the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "1h"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": true,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": 10
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "deprecated": false,
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "examples": {
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",\n  \"data\": [\n    {\n      \"time\": 1745366400000,\n      \"open\": \"93404.9\",\n      \"high\": \"93864.9\",\n      \"low\": \"92730\",\n      \"close\": \"92858.2\",\n      \"volume_usd\": \"1166471854.3026\"\n    },\n    {\n      \"time\": 1745370000000,\n      \"open\": \"92858.2\",\n      \"high\": \"93464.8\",\n      \"low\": \"92552\",\n      \"close\": \"92603.8\",\n      \"volume_usd\": \"871812560.3437\"\n    },\n    ...\n ]\n}    \n    \n    "
                  }
                }
              }
            }
          }
        }
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Delisted Pairs

This endpoint allows you to query all delisted trading pairs.

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "Binance": [ // exchange name
      {
        "instrument_id": "BTCUSD_PERP",// futures pair
        "base_asset": "BTC",// base asset
        "quote_asset": "USD"// quote asset
      },
      {
        "instrument_id": "BTCUSD_250627",
        "base_asset": "BTC",
        "quote_asset": "USD"
      },
      ....
      ],
    "Bitget": [
      {
        "instrument_id": "BTCUSDT_UMCBL",
        "base_asset": "BTC",
        "quote_asset": "USDT"
      },
      {
        "instrument_id": "ETHUSDT_UMCBL",
        "base_asset": "ETH",
        "quote_asset": "USDT"
      },
      ...
      ]
      ...
   }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/delisted-exchange-pairs": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesdelisted-exchange-pairs",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange Rank

This endpoint provides a ranking list of futures exchanges on CoinGlass.

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "exchange": "Binance",
      "open_interest_usd": 27564494330,
      "volume_usd": 54150896832,
      "liquidation_usd_24h": 58774453.06516198
    },
    {
      "exchange": "OKX",
      "open_interest_usd": 8586569027,
      "volume_usd": 22670494849,
      "liquidation_usd_24h": 19276388.77685
    },
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/indicators/rsi": {
      "get": {
        "description": "",
        "operationId": "get_new-endpoint",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": " Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "string"
            },
            "description": "Number of results per request.  Default: 1000, Maximum: 4500",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "window",
            "schema": {
              "type": "integer"
            },
            "description": "Window size — defines the number of data points used for indicator calculation (e.g., 14 for RSI)."
          },
          {
            "in": "query",
            "name": "series_type",
            "schema": {
              "type": "string"
            },
            "description": "Price type used in calculation. Supported values: open, high, low, close. Default: close."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### History (OHLC)

This endpoint provides open interest data in OHLC (open, high, low, close) candlestick format for futures trading pairs.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 2644845344000, // Timestamp (ms)
      "open": "2644845344",   // Open interest at interval start
      "high": "2692643311",   // Highest open interest during interval
      "low": "2576975597",    // Lowest open interest during interval
      "close": "2608846475"   // Open interest at interval end
    },
    {
      "time": 2608846475000, // Timestamp (ms)
      "open": "2608846475",  // Open interest at interval start
      "high": "2620807645",  // Highest open interest during interval
      "low": "2327236202",   // Lowest open interest during interval
      "close": "2340177420"  // Open interest at interval end
    },
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/open-interest/history": {
      "get": {
        "summary": "OHLC History",
        "description": "This API presents open interest data through OHLC (Open, High, Low, Close) candlestick charts.",
        "operationId": "oi-ohlc-histroy",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": " Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT).  Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default 1000, Max 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "unit",
            "in": "query",
            "required": false,
            "description": "Unit for the returned data, choose between 'usd' or 'coin'.",
            "schema": {
              "type": "string",
              "default": "usd"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 2644845344000, // Timestamp (ms)\n      \"open\": \"2644845344\",   // Open interest at interval start\n      \"high\": \"2692643311\",   // Highest open interest during interval\n      \"low\": \"2576975597\",    // Lowest open interest during interval\n      \"close\": \"2608846475\"   // Open interest at interval end\n    },\n    {\n      \"time\": 2608846475000, // Timestamp (ms)\n      \"open\": \"2608846475\",  // Open interest at interval start\n      \"high\": \"2620807645\",  // Highest open interest during interval\n      \"low\": \"2327236202\",   // Lowest open interest during interval\n      \"close\": \"2340177420\"  // Open interest at interval end\n    },\n    ....\n  ]\n}\n"
                  }
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Aggregated History (OHLC)

This endpoint provides aggregated open interest data across exchanges in OHLC (open, high, low, close) candlestick format.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 2644845344000, // Timestamp (ms)
      "open": "2644845344",   // Open interest at interval start
      "high": "2692643311",   // Highest open interest during interval
      "low": "2576975597",    // Lowest open interest during interval
      "close": "2608846475"   // Open interest at interval end
    },
    {
      "time": 2608846475000, // Timestamp (ms)
      "open": "2608846475",  // Open interest at interval start
      "high": "2620807645",  // Highest open interest during interval
      "low": "2327236202",   // Lowest open interest during interval
      "close": "2340177420"  // Open interest at interval end
    },
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/open-interest/aggregated-history": {
      "get": {
        "summary": "OHLC Aggregated History",
        "description": "This API presents aggregated open interest data using OHLC (Open, High, Low, Close) candlestick charts.",
        "operationId": "oi-ohlc-aggregated-history",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC).  Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "unit",
            "in": "query",
            "required": false,
            "description": "Unit for the returned data, choose between 'usd' or 'coin'.",
            "schema": {
              "type": "string",
              "default": "usd"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 2644845344000, // Timestamp (ms)\n      \"open\": \"2644845344\",   // Open interest at interval start\n      \"high\": \"2692643311\",   // Highest open interest during interval\n      \"low\": \"2576975597\",    // Lowest open interest during interval\n      \"close\": \"2608846475\"   // Open interest at interval end\n    },\n    {\n      \"time\": 2608846475000, // Timestamp (ms)\n      \"open\": \"2608846475\",  // Open interest at interval start\n      \"high\": \"2620807645\",  // Highest open interest during interval\n      \"low\": \"2327236202\",   // Lowest open interest during interval\n      \"close\": \"2340177420\"  // Open interest at interval end\n    },\n    ....\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Aggregated Stablecoin Margin History (OHLC)

This endpoint provides aggregated stablecoin-margined open interest data in OHLC (open, high, low, close) candlestick format.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 2644845344000, // Timestamp (ms)
      "open": "2644845344",   // Open interest at interval start
      "high": "2692643311",   // Highest open interest during interval
      "low": "2576975597",    // Lowest open interest during interval
      "close": "2608846475"   // Open interest at interval end
    },
    {
      "time": 2608846475000, // Timestamp (ms)
      "open": "2608846475",  // Open interest at interval start
      "high": "2620807645",  // Highest open interest during interval
      "low": "2327236202",   // Lowest open interest during interval
      "close": "2340177420"  // Open interest at interval end
    },
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/open-interest/aggregated-stablecoin-history": {
      "get": {
        "summary": "OHLC Aggregated Stablecoin Margin History",
        "description": "This API presents aggregated stablecoin margin open interest data using OHLC (Open, High, Low, Close) candlestick charts.",
        "operationId": "oi-ohlc-aggregated-stablecoin-margin-history",
        "parameters": [
          {
            "name": "exchange_list",
            "in": "query",
            "required": true,
            "description": "Comma-separated exchange names (e.g., \"Binance,OKX,Bybit\"). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC).Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 2644845344000, // Timestamp (ms)\n      \"open\": \"2644845344\",   // Open interest at interval start\n      \"high\": \"2692643311\",   // Highest open interest during interval\n      \"low\": \"2576975597\",    // Lowest open interest during interval\n      \"close\": \"2608846475\"   // Open interest at interval end\n    },\n    {\n      \"time\": 2608846475000, // Timestamp (ms)\n      \"open\": \"2608846475\",  // Open interest at interval start\n      \"high\": \"2620807645\",  // Highest open interest during interval\n      \"low\": \"2327236202\",   // Lowest open interest during interval\n      \"close\": \"2340177420\"  // Open interest at interval end\n    },\n    ....\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Aggregated Coin Margin History (OHLC)

This endpoint provides aggregated coin-margined open interest data in OHLC (open, high, low, close) candlestick format.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 2644845344000, // Timestamp (ms)
      "open": "2644845344",   // Open interest at interval start
      "high": "2692643311",   // Highest open interest during interval
      "low": "2576975597",    // Lowest open interest during interval
      "close": "2608846475"   // Open interest at interval end
    },
    {
      "time": 2608846475000, // Timestamp (ms)
      "open": "2608846475",  // Open interest at interval start
      "high": "2620807645",  // Highest open interest during interval
      "low": "2327236202",   // Lowest open interest during interval
      "close": "2340177420"  // Open interest at interval end
    },
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/open-interest/aggregated-coin-margin-history": {
      "get": {
        "summary": "OHLC Aggregated Coin Margin History",
        "description": "This API presents aggregated coin margin open interest data using OHLC (Open, High, Low, Close) candlestick charts.",
        "operationId": "oi-ohlc-aggregated-coin-margin-history",
        "parameters": [
          {
            "name": "exchange_list",
            "in": "query",
            "required": true,
            "description": "Comma-separated exchange names (e.g., \"Binance,OKX,Bybit\"). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC).Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange List

This endpoint provides open interest data for a specific coin across multiple exchanges.

***Cache / Update Frequency:*** 10 second for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "exchange": "All", // Exchange name; "All" means aggregated across all exchanges
      "symbol": "BTC", // Token symbol

      "open_interest_usd": 57437891724.5572, // Total open interest value in USD
      "open_interest_quantity": 659557.3064, // Total open interest quantity

      "open_interest_by_stable_coin_margin": 48920274435.15, // Open interest value in USD for stablecoin-margined futures
      "open_interest_quantity_by_coin_margin": 97551.2547, // Open interest quantity for coin-margined futures
      "open_interest_quantity_by_stable_coin_margin": 562006.0517, // Open interest quantity for stablecoin-margined futures

      "open_interest_change_percent_5m": 0.34, // Open interest change (%) in the last 5 minutes
      "open_interest_change_percent_15m": 0.59, // Open interest change (%) in the last 15 minutes
      "open_interest_change_percent_30m": 1.42, // Open interest change (%) in the last 30 minutes
      "open_interest_change_percent_1h": 2.27, // Open interest change (%) in the last 1 hour
      "open_interest_change_percent_4h": 2.95, // Open interest change (%) in the last 4 hours
      "open_interest_change_percent_24h": 0.9 // Open interest change (%) in the last 24 hours
    },
    {
      "exchange": "CME", // Exchange name
      "symbol": "BTC", // Token symbol

      "open_interest_usd": 12294999402.5, // Total open interest value in USD
      "open_interest_quantity": 141275.5, // Total open interest quantity

      "open_interest_by_stable_coin_margin": 12294999402.5, // Open interest value in USD for stablecoin-margined futures
      "open_interest_quantity_by_coin_margin": 0, // Open interest quantity for coin-margined futures
      "open_interest_quantity_by_stable_coin_margin": 141275.5, // Open interest quantity for stablecoin-margined futures

      "open_interest_change_percent_5m": 0.08, // Open interest change (%) in the last 5 minutes
      "open_interest_change_percent_15m": 0.14, // Open interest change (%) in the last 15 minutes
      "open_interest_change_percent_30m": 0.49, // Open interest change (%) in the last 30 minutes
      "open_interest_change_percent_1h": 1.13, // Open interest change (%) in the last 1 hour
      "open_interest_change_percent_4h": 2.4, // Open interest change (%) in the last 4 hours
      "open_interest_change_percent_24h": 2.08 // Open interest change (%) in the last 24 hours
    }
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/open-interest/exchange-list": {
      "get": {
        "summary": "Exchange List",
        "description": "This API retrieves open interest data for a coin from exchanges",
        "operationId": "oi-exchange-list",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC).Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"exchange\": \"All\", // Exchange name; \"All\" means aggregated across all exchanges\n      \"symbol\": \"BTC\", // Token symbol\n\n      \"open_interest_usd\": 57437891724.5572, // Total open interest value in USD\n      \"open_interest_quantity\": 659557.3064, // Total open interest quantity\n\n      \"open_interest_by_stable_coin_margin\": 48920274435.15, // Open interest value in USD for stablecoin-margined futures\n      \"open_interest_quantity_by_coin_margin\": 97551.2547, // Open interest quantity for coin-margined futures\n      \"open_interest_quantity_by_stable_coin_margin\": 562006.0517, // Open interest quantity for stablecoin-margined futures\n\n      \"open_interest_change_percent_5m\": 0.34, // Open interest change (%) in the last 5 minutes\n      \"open_interest_change_percent_15m\": 0.59, // Open interest change (%) in the last 15 minutes\n      \"open_interest_change_percent_30m\": 1.42, // Open interest change (%) in the last 30 minutes\n      \"open_interest_change_percent_1h\": 2.27, // Open interest change (%) in the last 1 hour\n      \"open_interest_change_percent_4h\": 2.95, // Open interest change (%) in the last 4 hours\n      \"open_interest_change_percent_24h\": 0.9 // Open interest change (%) in the last 24 hours\n    },\n    {\n      \"exchange\": \"CME\", // Exchange name\n      \"symbol\": \"BTC\", // Token symbol\n\n      \"open_interest_usd\": 12294999402.5, // Total open interest value in USD\n      \"open_interest_quantity\": 141275.5, // Total open interest quantity\n\n      \"open_interest_by_stable_coin_margin\": 12294999402.5, // Open interest value in USD for stablecoin-margined futures\n      \"open_interest_quantity_by_coin_margin\": 0, // Open interest quantity for coin-margined futures\n      \"open_interest_quantity_by_stable_coin_margin\": 141275.5, // Open interest quantity for stablecoin-margined futures\n\n      \"open_interest_change_percent_5m\": 0.08, // Open interest change (%) in the last 5 minutes\n      \"open_interest_change_percent_15m\": 0.14, // Open interest change (%) in the last 15 minutes\n      \"open_interest_change_percent_30m\": 0.49, // Open interest change (%) in the last 30 minutes\n      \"open_interest_change_percent_1h\": 1.13, // Open interest change (%) in the last 1 hour\n      \"open_interest_change_percent_4h\": 2.4, // Open interest change (%) in the last 4 hours\n      \"open_interest_change_percent_24h\": 2.08 // Open interest change (%) in the last 24 hours\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange History Chart

This endpoint retrieves historical open interest data for a specific cryptocurrency across exchanges, formatted for chart display.

***Cache / Update Frequency:*** 10 second for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "time_list": [1721649600000, ...], // List of timestamps (in milliseconds)
    "price_list": [67490.3, ...], // List of prices corresponding to each timestamp

    "data_map": { // Open interest data of futures from each exchange
      "Binance": [8018229234, ...], // Binance open interest (corresponds to time_list)
      "Bitmex": [395160842, ...] // BitMEX open interest (corresponds to time_list)
      // ...
    }
  }
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/open-interest/exchange-history-chart": {
      "get": {
        "summary": "Exchange History Chart",
        "description": "This API retrieves historical open interest data for a cryptocurrency from exchanges, and the data is formatted for chart presentation.",
        "operationId": "oi-exchange-history-chart",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC).  Check supported coins through the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for the data (e.g., all, 1m, 15m, 1h, 4h, 12h).",
            "schema": {
              "type": "string",
              "default": "12h"
            }
          },
          {
            "name": "unit",
            "in": "query",
            "required": false,
            "description": "Unit for the returned data, choose between 'usd' or 'coin'.",
            "schema": {
              "type": "string",
              "default": "usd"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"time_list\": [1721649600000, ...], // List of timestamps (in milliseconds)\n    \"price_list\": [67490.3, ...], // List of prices corresponding to each timestamp\n\n    \"data_map\": { // Open interest data of futures from each exchange\n      \"Binance\": [8018229234, ...], // Binance open interest (corresponds to time_list)\n      \"Bitmex\": [395160842, ...] // BitMEX open interest (corresponds to time_list)\n      // ...\n    }\n  }\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### History (OHLC)

This endpoint provides funding rate data in OHLC (open, high, low, close) candlestick format for futures trading pairs.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1658880000000, // Timestamp (milliseconds)
      "open": "0.004603",     // Opening funding rate
      "high": "0.009388",     // Highest funding rate
      "low": "-0.005063",     // Lowest funding rate
      "close": "0.009229"     // Closing funding rate
    },
    {
      "time": 1658966400000, // Timestamp (milliseconds)
      "open": "0.009229",     // Opening funding rate
      "high": "0.01",         // Highest funding rate
      "low": "0.007794",      // Lowest funding rate
      "close": "0.01"         // Closing funding rate
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/funding-rate/history": {
      "get": {
        "summary": "OHLC History",
        "description": "This API presents funding rate data through OHLC (Open, High, Low, Close) candlestick charts.",
        "operationId": "fr-ohlc-histroy",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1658880000000, // Timestamp (milliseconds)\n      \"open\": \"0.004603\",     // Opening funding rate\n      \"high\": \"0.009388\",     // Highest funding rate\n      \"low\": \"-0.005063\",     // Lowest funding rate\n      \"close\": \"0.009229\"     // Closing funding rate\n    },\n    {\n      \"time\": 1658966400000, // Timestamp (milliseconds)\n      \"open\": \"0.009229\",     // Opening funding rate\n      \"high\": \"0.01\",         // Highest funding rate\n      \"low\": \"0.007794\",      // Lowest funding rate\n      \"close\": \"0.01\"         // Closing funding rate\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### OI Weight History (OHLC)

This endpoint provides open interest-weighted funding rate data in OHLC (open, high, low, close) candlestick format for futures cryptocurrencies.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1658880000000, // Timestamp (milliseconds)
      "open": "0.004603",     // Opening funding rate
      "high": "0.009388",     // Highest funding rate
      "low": "-0.005063",     // Lowest funding rate
      "close": "0.009229"     // Closing funding rate
    },
    {
      "time": 1658966400000, // Timestamp (milliseconds)
      "open": "0.009229",     // Opening funding rate
      "high": "0.01",         // Highest funding rate
      "low": "0.007794",      // Lowest funding rate
      "close": "0.01"         // Closing funding rate
    }
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/funding-rate/oi-weight-history": {
      "get": {
        "summary": "OI Weight OHLC History",
        "description": "This API presents open interest-weight data through OHLC (Open, High, Low, Close) candlestick charts.",
        "operationId": "oi-weight-ohlc-history",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in seconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in seconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1658880000000, // Timestamp (milliseconds)\n      \"open\": \"0.004603\",     // Opening funding rate\n      \"high\": \"0.009388\",     // Highest funding rate\n      \"low\": \"-0.005063\",     // Lowest funding rate\n      \"close\": \"0.009229\"     // Closing funding rate\n    },\n    {\n      \"time\": 1658966400000, // Timestamp (milliseconds)\n      \"open\": \"0.009229\",     // Opening funding rate\n      \"high\": \"0.01\",         // Highest funding rate\n      \"low\": \"0.007794\",      // Lowest funding rate\n      \"close\": \"0.01\"         // Closing funding rate\n    }\n  ]\n}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Vol Weight History (OHLC)

This endpoint provides volume-weighted funding rate data in OHLC (open, high, low, close) candlestick format for futures cryptocurrencies.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1658880000000, // Timestamp (milliseconds)
      "open": "0.004603",     // Opening funding rate
      "high": "0.009388",     // Highest funding rate
      "low": "-0.005063",     // Lowest funding rate
      "close": "0.009229"     // Closing funding rate
    },
    {
      "time": 1658966400000, // Timestamp (milliseconds)
      "open": "0.009229",     // Opening funding rate
      "high": "0.01",         // Highest funding rate
      "low": "0.007794",      // Lowest funding rate
      "close": "0.01"         // Closing funding rate
    }
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/funding-rate/vol-weight-history": {
      "get": {
        "summary": "Vol Weight OHLC History",
        "description": "This API presents volume-weight data through OHLC (Open, High, Low, Close) candlestick charts.",
        "operationId": "vol-weight-ohlc-history",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange List

This endpoint provides funding rate data from exchanges.

***Cache / Update Frequency:*** 20 second for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "symbol": "BTC", // Symbol
      "stablecoin_margin_list": [ // USDT/USD margin mode
        {
          "exchange": "Binance", // Exchange
          "funding_rate_interval": 8, // Funding rate interval (hours)
          "funding_rate": 0.007343, // Current funding rate
          "next_funding_time": 1745222400000 // Next funding time (milliseconds)
        },
        {
          "exchange": "OKX", // Exchange
          "funding_rate_interval": 8, // Funding rate interval (hours)
          "funding_rate": 0.00736901950628, // Current funding rate
          "next_funding_time": 1745222400000 // Next funding time (milliseconds)
        }
      ],
      "token_margin_list": [ // Coin-margined mode
        {
          "exchange": "Binance", // Exchange
          "funding_rate_interval": 8, // Funding rate interval (hours)
          "funding_rate": -0.001829, // Current funding rate
          "next_funding_time": 1745222400000 // Next funding time (milliseconds)
        }
      ]
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/funding-rate/exchange-list": {
      "get": {
        "summary": "Exchange List",
        "description": "This API retrieves funding rate data from exchanges",
        "operationId": "fr-exchange-list",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"symbol\": \"BTC\", // Symbol\n      \"stablecoin_margin_list\": [ // USDT/USD margin mode\n        {\n          \"exchange\": \"Binance\", // Exchange\n          \"funding_rate_interval\": 8, // Funding rate interval (hours)\n          \"funding_rate\": 0.007343, // Current funding rate\n          \"next_funding_time\": 1745222400000 // Next funding time (milliseconds)\n        },\n        {\n          \"exchange\": \"OKX\", // Exchange\n          \"funding_rate_interval\": 8, // Funding rate interval (hours)\n          \"funding_rate\": 0.00736901950628, // Current funding rate\n          \"next_funding_time\": 1745222400000 // Next funding time (milliseconds)\n        }\n      ],\n      \"token_margin_list\": [ // Coin-margined mode\n        {\n          \"exchange\": \"Binance\", // Exchange\n          \"funding_rate_interval\": 8, // Funding rate interval (hours)\n          \"funding_rate\": -0.001829, // Current funding rate\n          \"next_funding_time\": 1745222400000 // Next funding time (milliseconds)\n        }\n      ]\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Cumulative Exchange List

This endpoint provides cumulative funding rate data from exchanges.

***Cache / Update Frequency:*** 1 hour for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "symbol": "BTC", // Symbol
      "stablecoin_margin_list": [ // Accumulated funding rate for USDT/USD margin mode
        {
          "exchange": "BINANCE", // Exchange name
          "funding_rate": 0.001873 // Accumulated funding rate
        },
        {
          "exchange": "OKX", // Exchange name
          "funding_rate": 0.00775484 // Accumulated funding rate
        }
      ],

      "token_margin_list": [ // Accumulated funding rate for coin-margined mode
        {
          "exchange": "BINANCE", // Exchange name
          "funding_rate": -0.003149 // Accumulated funding rate
        }
      ]
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/funding-rate/accumulated-exchange-list": {
      "get": {
        "summary": "Cumulative Exchange List",
        "description": "This API retrieves cumulative funding rate data from exchanges.",
        "operationId": "cumulative-exchange-list",
        "parameters": [
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for the data (e.g.,1d, 7d, 30d, 365d).",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"symbol\": \"BTC\", // Symbol\n      \"stablecoin_margin_list\": [ // Accumulated funding rate for USDT/USD margin mode\n        {\n          \"exchange\": \"BINANCE\", // Exchange name\n          \"funding_rate\": 0.001873 // Accumulated funding rate\n        },\n        {\n          \"exchange\": \"OKX\", // Exchange name\n          \"funding_rate\": 0.00775484 // Accumulated funding rate\n        }\n      ],\n\n      \"token_margin_list\": [ // Accumulated funding rate for coin-margined mode\n        {\n          \"exchange\": \"BINANCE\", // Exchange name\n          \"funding_rate\": -0.003149 // Accumulated funding rate\n        }\n      ]\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Arbitrage

This endpoint provides funding rate arbitrage data across exchanges for futures cryptocurrencies.

***Cache / Update Frequency:*** 20 second for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "symbol": "SUPRA", // Token symbol
      "buy": { //  (lower funding rate)
        "exchange": "MEXC", // Exchange name
        "open_interest_usd": 848218.2833, // Open interest in USD on the exchange
        "funding_rate_interval": 4, // Funding rate interval (hours)
        "funding_rate": -0.994 // Current funding rate (%)
      },
      "sell": { //  (higher funding rate)
        "exchange": "Gate.io", // Exchange name
        "open_interest_usd": 448263.5072, // Open interest in USD on the exchange
        "funding_rate_interval": 4, // Funding rate interval (hours)
        "funding_rate": 0.005 // Current funding rate (%)
      },
      "apr": 2187.81, // Annual Percentage Rate (APR, %)
      "funding": 0.999, // Funding rate difference (between long and short)
      "fee": 0.03, // Total trading fee (both sides)
      "spread": -0.09, // Price spread between platforms (%)
      "next_funding_time": 1745222400000 // Next funding settlement time (timestamp in milliseconds)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/funding-rate/arbitrage": {
      "get": {
        "summary": "Arbitrage",
        "description": "",
        "operationId": "fr-arbitrage",
        "parameters": [
          {
            "name": "usd",
            "in": "query",
            "required": true,
            "description": "Investment principal for arbitrage (e.g., 10000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": 10000
            }
          },
          {
            "in": "query",
            "name": "exchange_list",
            "schema": {
              "type": "string"
            },
            "description": "List of exchange names to retrieve data from (e.g.,  'Binance,OKX,Bybit')"
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"symbol\": \"SUPRA\", // Token symbol\n      \"buy\": { // Suggested long platform (lower funding rate)\n        \"exchange\": \"MEXC\", // Exchange name\n        \"open_interest_usd\": 848218.2833, // Open interest in USD on the exchange\n        \"funding_rate_interval\": 4, // Funding rate interval (hours)\n        \"funding_rate\": -0.994 // Current funding rate (%)\n      },\n      \"sell\": { // Suggested short platform (higher funding rate)\n        \"exchange\": \"Gate.io\", // Exchange name\n        \"open_interest_usd\": 448263.5072, // Open interest in USD on the exchange\n        \"funding_rate_interval\": 4, // Funding rate interval (hours)\n        \"funding_rate\": 0.005 // Current funding rate (%)\n      },\n      \"apr\": 2187.81, // Annual Percentage Rate (APR, %)\n      \"funding\": 0.999, // Funding rate difference (between long and short)\n      \"fee\": 0.03, // Total trading fee (both sides)\n      \"spread\": -0.09, // Price spread between platforms (%)\n      \"next_funding_time\": 1745222400000 // Next funding settlement time (timestamp in milliseconds)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Global Account Ratio

This endpoint provides the long/short account ratio history for trading pairs on a specific exchange.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1741604400000, // Timestamp (in milliseconds)
      "global_account_long_percent": 73.88, // Long position percentage of accounts (%)
      "global_account_short_percent": 26.12, // Short position percentage of accounts (%)
      "global_account_long_short_ratio": 2.83 // Long/Short ratio of accounts
    },
    {
      "time": 1741608000000, // Timestamp (in milliseconds)
      "global_account_long_percent": 73.24, // Long position percentage of accounts (%)
      "global_account_short_percent": 26.76, // Short position percentage of accounts (%)
      "global_account_long_short_ratio": 2.74 // Long/Short ratio of accounts
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/global-long-short-account-ratio/history": {
      "get": {
        "summary": "Global Account Ratio",
        "description": "This API retrieves the long/short account ratio for trading pairs on an exchange",
        "operationId": "global-longshort-account-ratio",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741604400000, // Timestamp (in milliseconds)\n      \"global_account_long_percent\": 73.88, // Long position percentage of accounts (%)\n      \"global_account_short_percent\": 26.12, // Short position percentage of accounts (%)\n      \"global_account_long_short_ratio\": 2.83 // Long/Short ratio of accounts\n    },\n    {\n      \"time\": 1741608000000, // Timestamp (in milliseconds)\n      \"global_account_long_percent\": 73.24, // Long position percentage of accounts (%)\n      \"global_account_short_percent\": 26.76, // Short position percentage of accounts (%)\n      \"global_account_long_short_ratio\": 2.74 // Long/Short ratio of accounts\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false,
        "security": [
          {
            "sec0": []
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Top Account Ratio History

This endpoint provides historical data for the long/short account ratio of top traders.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1741615200000, // Timestamp (in milliseconds)
      "top_account_long_percent": 73.3, // Long position percentage of top accounts (%)
      "top_account_short_percent": 26.7, // Short position percentage of top accounts (%)
      "top_account_long_short_ratio": 2.75 // Long/Short ratio of top accounts
    },
    {
      "time": 1741618800000, // Timestamp (in milliseconds)
      "top_account_long_percent": 74.18, // Long position percentage of top accounts (%)
      "top_account_short_percent": 25.82, // Short position percentage of top accounts (%)
      "top_account_long_short_ratio": 2.87 // Long/Short ratio of top accounts
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/top-long-short-account-ratio/history": {
      "get": {
        "summary": "Top Account Ratio History",
        "description": "This API retrieves historical data for the long/short ratio of top accounts.",
        "operationId": "top-longshort-account-ratio",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741615200000, // Timestamp (in milliseconds)\n      \"top_account_long_percent\": 73.3, // Long position percentage of top accounts (%)\n      \"top_account_short_percent\": 26.7, // Short position percentage of top accounts (%)\n      \"top_account_long_short_ratio\": 2.75 // Long/Short ratio of top accounts\n    },\n    {\n      \"time\": 1741618800000, // Timestamp (in milliseconds)\n      \"top_account_long_percent\": 74.18, // Long position percentage of top accounts (%)\n      \"top_account_short_percent\": 25.82, // Short position percentage of top accounts (%)\n      \"top_account_long_short_ratio\": 2.87 // Long/Short ratio of top accounts\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Top Position Ratio History

This endpoint provides historical data for the long/short position ratio of top traders.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1741615200000, // Timestamp (in milliseconds)
      "top_position_long_percent": 64.99, // Long position percentage of top positions (%)
      "top_position_short_percent": 35.01, // Short position percentage of top positions (%)
      "top_position_long_short_ratio": 1.86 // Long/Short ratio of top positions
    },
    {
      "time": 1741618800000, // Timestamp (in milliseconds)
      "top_position_long_percent": 64.99, // Long position percentage of top positions (%)
      "top_position_short_percent": 35.01, // Short position percentage of top positions (%)
      "top_position_long_short_ratio": 1.86 // Long/Short ratio of top positions
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/top-long-short-position-ratio/history": {
      "get": {
        "summary": "Top Position Ratio History",
        "description": "This API retrieves historical data for the long/short ratio of positions by top accounts.",
        "operationId": "top-longshort-position-ratio",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741615200000, // Timestamp (in milliseconds)\n      \"top_position_long_percent\": 64.99, // Long position percentage of top positions (%)\n      \"top_position_short_percent\": 35.01, // Short position percentage of top positions (%)\n      \"top_position_long_short_ratio\": 1.86 // Long/Short ratio of top positions\n    },\n    {\n      \"time\": 1741618800000, // Timestamp (in milliseconds)\n      \"top_position_long_percent\": 64.99, // Long position percentage of top positions (%)\n      \"top_position_short_percent\": 35.01, // Short position percentage of top positions (%)\n      \"top_position_long_short_ratio\": 1.86 // Long/Short ratio of top positions\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange Taker Buy/Sell Ratio

This endpoint provides the long/short ratio of aggregated taker buy/sell volumes across exchanges.

***Cache / Update Frequency:*** 1 second for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "symbol": "BTC", // Token symbol
    "buy_ratio": 51.01, // Buy ratio (%)
    "sell_ratio": 48.99, // Sell ratio (%)
    "buy_vol_usd": 1112108532.1688, // Total buy volume (USD)
    "sell_vol_usd": 1068220541.0417, // Total sell volume (USD)
    "exchange_list": [ // Buy/sell data per exchange
      {
        "exchange": "Binance", // Exchange name
        "buy_ratio": 49.22, // Buy ratio (%)
        "sell_ratio": 50.78, // Sell ratio (%)
        "buy_vol_usd": 240077939.5811, // Buy volume (USD)
        "sell_vol_usd": 247674925.1653 // Sell volume (USD)
      },
      {
        "exchange": "OKX", // Exchange name
        "buy_ratio": 50.84, // Buy ratio (%)
        "sell_ratio": 49.16, // Sell ratio (%)
        "buy_vol_usd": 108435724.6214, // Buy volume (USD)
        "sell_vol_usd": 104834502.5904 // Sell volume (USD)
      }
    ]
  }
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/taker-buy-sell-volume/exchange-list": {
      "get": {
        "summary": "Exchange Taker Buy/Sell Ratio",
        "description": "This API retrieves the long/short ratio of aggregated taker buy/sell volumes for exchanges.",
        "operationId": "taker-buysell-volume-exchange-list",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC).  Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for the data (e.g., 5m, 15m, 30m, 1h, 4h,12h, 24h).",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"symbol\": \"BTC\", // Token symbol\n    \"buy_ratio\": 51.01, // Buy ratio (%)\n    \"sell_ratio\": 48.99, // Sell ratio (%)\n    \"buy_vol_usd\": 1112108532.1688, // Total buy volume (USD)\n    \"sell_vol_usd\": 1068220541.0417, // Total sell volume (USD)\n    \"exchange_list\": [ // Buy/sell data per exchange\n      {\n        \"exchange\": \"Binance\", // Exchange name\n        \"buy_ratio\": 49.22, // Buy ratio (%)\n        \"sell_ratio\": 50.78, // Sell ratio (%)\n        \"buy_vol_usd\": 240077939.5811, // Buy volume (USD)\n        \"sell_vol_usd\": 247674925.1653 // Sell volume (USD)\n      },\n      {\n        \"exchange\": \"OKX\", // Exchange name\n        \"buy_ratio\": 50.84, // Buy ratio (%)\n        \"sell_ratio\": 49.16, // Sell ratio (%)\n        \"buy_vol_usd\": 108435724.6214, // Buy volume (USD)\n        \"sell_vol_usd\": 104834502.5904 // Sell volume (USD)\n      }\n    ]\n  }\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Net Long/Short Position

This endpoint provides the historical net position data for futures, including the net_long_change and net_short_change values.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "net_long_change": -478.43,
      "net_short_change": 0,
      "time": 1751652000000
    },
    {
      "net_long_change": -776.79,
      "net_short_change": 0,
      "time": 1751655600000
    },
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/volume/footprint-history": {
      "get": {
        "description": "",
        "operationId": "get_new-endpoint-1",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Spot exchange names (Supported Binance, OKX,Bybit,Hyperliquid)",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer",
              "format": "int32"
            },
            "description": "Number of results per request. Default: 1000, Maximum: 1000"
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "default": "",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Net Long/Short Position (v2)

This endpoint provides the historical net position data for futures, including the net_long_change and net_short_change values.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "net_long_change": -478.43,
      "net_short_change": 0,
      "time": 1751652000000
    },
    {
      "net_long_change": -776.79,
      "net_short_change": 0,
      "time": 1751655600000
    },
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/v2/net-position/history": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesv2net-positionhistory",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Currently available for Binance exchange only.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "h1"
            },
            "required": true,
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w"
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer",
              "format": "int32"
            },
            "description": "Number of results per request. Default: 1000, Maximum: 1000"
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Liquidation History

This endpoint provides historical data for long and short liquidations of a trading pair on the exchange.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1658880000000, // Timestamp (milliseconds)
      "long_liquidation_usd": "2369935.19562", // Long position liquidation amount (USD)
      "short_liquidation_usd": "6947459.43674" // Short position liquidation amount (USD)
    },
    {
      "time": 1658966400000, // Timestamp (milliseconds)
      "long_liquidation_usd": "5118407.85124", // Long position liquidation amount (USD)
      "short_liquidation_usd": "8517330.44192" // Short position liquidation amount (USD)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/history": {
      "get": {
        "summary": "Liquidation History",
        "description": "This API retrieves historical data for both long and short liquidations of a trading pair on the exchange",
        "operationId": "liquidation-history",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1658880000000, // Timestamp (milliseconds)\n      \"long_liquidation_usd\": \"2369935.19562\", // Long position liquidation amount (USD)\n      \"short_liquidation_usd\": \"6947459.43674\" // Short position liquidation amount (USD)\n    },\n    {\n      \"time\": 1658966400000, // Timestamp (milliseconds)\n      \"long_liquidation_usd\": \"5118407.85124\", // Long position liquidation amount (USD)\n      \"short_liquidation_usd\": \"8517330.44192\" // Short position liquidation amount (USD)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Liquidation History

This endpoint provides aggregated historical data for both long and short liquidations of a coin across multiple exchanges.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

<br />

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1658966400000, // Timestamp (milliseconds) 
      "aggregated_long_liquidation_usd": 5916885.14234,//aggregated Long position liquidation amount (USD)
      "aggregated_short_liquidation_usd": 12969583.87632 //aggregated Short position liquidation amount (USD)
    },
    {
      "time": 1659052800000,  // Timestamp (milliseconds)
      "aggregated_long_liquidation_usd": 5345708.23191, //aggregated Long position liquidation amount (USD)
      "aggregated_short_liquidation_usd": 6454875.54909 //aggregated Short position liquidation amount (USD)
    },
  ]
}


```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/aggregated-history": {
      "get": {
        "summary": "Liquidation Aggregated History",
        "description": "This API retrieves aggregated historical data for both long and short liquidations of a coin on the exchange",
        "operationId": "aggregated-liquidation-history",
        "parameters": [
          {
            "name": "exchange_list",
            "in": "query",
            "required": true,
            "description": "List of exchange names to retrieve data from (e.g.,  'Binance, OKX, Bybit')",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1658966400000, // Timestamp (milliseconds) \n      \"aggregated_long_liquidation_usd\": 5916885.14234,//aggregated Long position liquidation amount (USD)\n      \"aggregated_short_liquidation_usd\": 12969583.87632 //aggregated Short position liquidation amount (USD)\n    },\n    {\n      \"time\": 1659052800000,  // Timestamp (milliseconds)\n      \"aggregated_long_liquidation_usd\": 5345708.23191, //aggregated Long position liquidation amount (USD)\n      \"aggregated_short_liquidation_usd\": 6454875.54909 //aggregated Short position liquidation amount (USD)\n    },\n  ]\n}\n\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Liquidation Coin List

This endpoint provides liquidation data for all coins on a specific exchange.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "symbol": "BTC", // Token symbol
      "liquidation_usd_24h": 82280481.50425325, // Total liquidation amount in the past 24 hours (USD)
      "long_liquidation_usd_24h": 68437447.33734027, // Long position liquidation in the past 24 hours (USD)
      "short_liquidation_usd_24h": 13843034.16691298, // Short position liquidation in the past 24 hours (USD)

      "liquidation_usd_12h": 68331844.36224127, // Total liquidation in the past 12 hours
      "long_liquidation_usd_12h": 66614158.47451427, // Long liquidation (12h)
      "short_liquidation_usd_12h": 1717685.887727, // Short liquidation (12h)

      "liquidation_usd_4h": 11381137.080643, // Total liquidation in the past 4 hours
      "long_liquidation_usd_4h": 10921633.272973, // Long liquidation (4h)
      "short_liquidation_usd_4h": 459503.80767, // Short liquidation (4h)

      "liquidation_usd_1h": 3283635.95309, // Total liquidation in the past 1 hour
      "long_liquidation_usd_1h": 3182915.16289, // Long liquidation (1h)
      "short_liquidation_usd_1h": 100720.7902 // Short liquidation (1h)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/coin-list": {
      "get": {
        "summary": "Liquidation Coin List",
        "description": "This API retrieves liquidation data for all coins on the exchange",
        "operationId": "liquidation-coin-list",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"symbol\": \"BTC\", // Token symbol\n      \"liquidation_usd_24h\": 82280481.50425325, // Total liquidation amount in the past 24 hours (USD)\n      \"long_liquidation_usd_24h\": 68437447.33734027, // Long position liquidation in the past 24 hours (USD)\n      \"short_liquidation_usd_24h\": 13843034.16691298, // Short position liquidation in the past 24 hours (USD)\n\n      \"liquidation_usd_12h\": 68331844.36224127, // Total liquidation in the past 12 hours\n      \"long_liquidation_usd_12h\": 66614158.47451427, // Long liquidation (12h)\n      \"short_liquidation_usd_12h\": 1717685.887727, // Short liquidation (12h)\n\n      \"liquidation_usd_4h\": 11381137.080643, // Total liquidation in the past 4 hours\n      \"long_liquidation_usd_4h\": 10921633.272973, // Long liquidation (4h)\n      \"short_liquidation_usd_4h\": 459503.80767, // Short liquidation (4h)\n\n      \"liquidation_usd_1h\": 3283635.95309, // Total liquidation in the past 1 hour\n      \"long_liquidation_usd_1h\": 3182915.16289, // Long liquidation (1h)\n      \"short_liquidation_usd_1h\": 100720.7902 // Short liquidation (1h)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Liquidation Exchange List

This endpoint provides liquidation data for a specific coin across all exchanges.

***Cache / Update Frequency:*** 10 second for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "exchange": "All", // Total data from all exchanges
      "liquidation_usd": 14673519.81739075, // Total liquidation amount (USD)
      "long_liquidation_usd": 451394.17404598, // Long position liquidation amount (USD)
      "short_liquidation_usd": 14222125.64334477 // Short position liquidation amount (USD)
    },
    {
      "exchange": "Bybit", // Exchange name
      "liquidation_usd": 4585290.13404, // Total liquidation amount (USD)
      "long_liquidation_usd": 104560.13885, // Long position liquidation (USD)
      "short_liquidation_usd": 4480729.99519 // Short position liquidation (USD)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/exchange-list": {
      "get": {
        "summary": "Liquidation Exchange List",
        "description": "This API retrieves liquidation data for coins across all exchanges",
        "operationId": "liquidation-exchange-list",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": false,
            "description": "Trading coin (e.g., BTC).  Retrieve supported coins via the 'supported-coins' API. When symbol = '', return total liquidations across all cryptocurrencies.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for data aggregation.  Supported values: 1h, 4h, 12h, 24h.",
            "schema": {
              "type": "string",
              "default": "1h"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"exchange\": \"All\", // Total data from all exchanges\n      \"liquidation_usd\": 14673519.81739075, // Total liquidation amount (USD)\n      \"long_liquidation_usd\": 451394.17404598, // Long position liquidation amount (USD)\n      \"short_liquidation_usd\": 14222125.64334477 // Short position liquidation amount (USD)\n    },\n    {\n      \"exchange\": \"Bybit\", // Exchange name\n      \"liquidation_usd\": 4585290.13404, // Total liquidation amount (USD)\n      \"long_liquidation_usd\": 104560.13885, // Long position liquidation (USD)\n      \"short_liquidation_usd\": 4480729.99519 // Short position liquidation (USD)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Liquidation Order

This endpoint provides liquidation order data from the past 7 days, including exchange, trading pair, and liquidation amount details.

***Cache / Update Frequency:*** 1 second for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "exchange_name": "BINANCE", // Exchange name
      "symbol": "BTCUSDT", // Trading pair symbol
      "base_asset": "BTC", // Base asset
      "price": 87535.9, // Liquidation price
      "usd_value": 205534.2932, // Transaction amount (USD)
      "side": 2, // Order direction (1: Buy, 2: Sell)
      "time": 1745216319263 // Timestamp
    },
    {
      "exchange_name": "BINANCE", // Exchange name
      "symbol": "BTCUSDT", // Trading pair symbol
      "base_asset": "BTC", // Base asset
      "price": 87465.2, // Liquidation price
      "usd_value": 15918.6664, // Transaction amount (USD)
      "side": 2, // Order direction (1: Buy, 2: Sell)
      "time": 1745215647165 // Timestamp
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/order": {
      "get": {
        "summary": "Liquidation Order",
        "description": "This API retrieves liquidation orders within the past 7 days, including details about the specific exchange, trading pairs, and liquidation amounts",
        "operationId": "liquidation-order",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance, OKX). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "min_liquidation_amount",
            "in": "query",
            "required": true,
            "description": "Minimum threshold for liquidation events.  Max 200 records per request.",
            "schema": {
              "type": "string",
              "default": "10000"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"exchange_name\": \"BINANCE\", // Exchange name\n      \"symbol\": \"BTCUSDT\", // Trading pair symbol\n      \"base_asset\": \"BTC\", // Base asset\n      \"price\": 87535.9, // Liquidation price\n      \"usd_value\": 205534.2932, // Transaction amount (USD)\n      \"side\": 2, // Order direction (1: Buy, 2: Sell)\n      \"time\": 1745216319263 // Timestamp\n    },\n    {\n      \"exchange_name\": \"BINANCE\", // Exchange name\n      \"symbol\": \"BTCUSDT\", // Trading pair symbol\n      \"base_asset\": \"BTC\", // Base asset\n      \"price\": 87465.2, // Liquidation price\n      \"usd_value\": 15918.6664, // Transaction amount (USD)\n      \"side\": 2, // Order direction (1: Buy, 2: Sell)\n      \"time\": 1745215647165 // Timestamp\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Liquidation Heatmap Model1

This endpoint provides liquidation levels on a heatmap chart for trading pairs, calculated based on market data and liquidation leverage levels.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "y_axis": [47968.54, 48000.00, 48031.46], // Y-axis price levels
    "liquidation_leverage_data": [
      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation leverage ]
      [6, 123, 318624.82],
      [7, 122, 1527940.12]
    ],
    "price_candlesticks": [
      [
        1722676500, // Timestamp (seconds)
        "61486",    // Open price
        "61596.4",  // High price
        "61434.4",  // Low price
        "61539.9",  // Close price
        "63753192.1129" // Trading volume (USD)
      ],
      [
        1722676800,
        "61539.9",
        "61610.0",
        "61480.0",
        "61590.5",
        "42311820.8720"
      ]
    ]
  }
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/heatmap/model1": {
      "get": {
        "summary": "Liquidation Heatmap",
        "description": "This API presents liquidation levels on the chart by calculating them based on market data and various leverage amounts",
        "operationId": "liquidation-heatmap",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance, OKX). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for data aggregation. Supported values: 12h, 24h, 3d, 7d, 30d, 90d, 180d, 1y.",
            "schema": {
              "type": "string",
              "default": "3d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"y_axis\": [47968.54, 48000.00, 48031.46], // Y-axis price levels\n    \"liquidation_leverage_data\": [\n      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation amount in USD]\n      [6, 123, 318624.82],\n      [7, 122, 1527940.12]\n    ],\n    \"price_candlesticks\": [\n      [\n        1722676500, // Timestamp (seconds)\n        \"61486\",    // Open price\n        \"61596.4\",  // High price\n        \"61434.4\",  // Low price\n        \"61539.9\",  // Close price\n        \"63753192.1129\" // Trading volume (USD)\n      ],\n      [\n        1722676800,\n        \"61539.9\",\n        \"61610.0\",\n        \"61480.0\",\n        \"61590.5\",\n        \"42311820.8720\"\n      ]\n    ]\n  }\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Liquidation Heatmap Model2

This endpoint provides liquidation levels on a heatmap chart for trading pairs, calculated based on market data and liquidation leverage levels.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "y_axis": [47968.54, 48000.00, 48031.46], // Y-axis price levels
    "liquidation_leverage_data": [
      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation leverage]
      [6, 123, 318624.82],
      [7, 122, 1527940.12]
    ],
    "price_candlesticks": [
      [
        1722676500, // Timestamp (seconds)
        "61486",    // Open price
        "61596.4",  // High price
        "61434.4",  // Low price
        "61539.9",  // Close price
        "63753192.1129" // Trading volume (USD)
      ],
      [
        1722676800,
        "61539.9",
        "61610.0",
        "61480.0",
        "61590.5",
        "42311820.8720"
      ]
    ]
  }
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/heatmap/model2": {
      "get": {
        "summary": "Liquidation Heatmap Model2",
        "description": "This API presents liquidation levels on the chart by calculating them based on market data and various leverage amounts",
        "operationId": "liquidation-heatmap-model2",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name  eg. Binance ，OKX （ Check supported exchanges through the 'supported-exchange-pair' API.）",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair eg. BTCUSDT   （ Check supported pair through the 'supported-exchange-pair' API.）",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "range",
            "in": "query",
            "description": "12h, 24h, 3d, 7d, 30d, 90d, 180d, 1y",
            "required": true,
            "schema": {
              "type": "string",
              "default": "3d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"y_axis\": [47968.54, 48000.00, 48031.46], // Y-axis price levels\n    \"liquidation_leverage_data\": [\n      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation amount in USD]\n      [6, 123, 318624.82],\n      [7, 122, 1527940.12]\n    ],\n    \"price_candlesticks\": [\n      [\n        1722676500, // Timestamp (seconds)\n        \"61486\",    // Open price\n        \"61596.4\",  // High price\n        \"61434.4\",  // Low price\n        \"61539.9\",  // Close price\n        \"63753192.1129\" // Trading volume (USD)\n      ],\n      [\n        1722676800,\n        \"61539.9\",\n        \"61610.0\",\n        \"61480.0\",\n        \"61590.5\",\n        \"42311820.8720\"\n      ]\n    ]\n  }\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Liquidation Heatmap Model3

This endpoint provides liquidation levels on a heatmap chart for trading pairs, calculated based on market data and liquidation leverage levels.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "y_axis": [47968.54, 48000.00, 48031.46], // Y-axis price levels
    "liquidation_leverage_data": [
      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation leverage]
      [6, 123, 318624.82],
      [7, 122, 1527940.12]
    ],
    "price_candlesticks": [
      [
        1722676500, // Timestamp (seconds)
        "61486",    // Open price
        "61596.4",  // High price
        "61434.4",  // Low price
        "61539.9",  // Close price
        "63753192.1129" // Trading volume (USD)
      ],
      [
        1722676800,
        "61539.9",
        "61610.0",
        "61480.0",
        "61590.5",
        "42311820.8720"
      ]
    ]
  }
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/heatmap/model3": {
      "get": {
        "summary": "Liquidation Heatmap Model3",
        "description": "This API presents liquidation levels on the chart by calculating them based on market data and various leverage amounts",
        "operationId": "liquidation-heatmap-model3",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance, OKX). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for data aggregation. Supported values: 12h, 24h, 3d, 7d, 30d, 90d, 180d, 1y.",
            "schema": {
              "type": "string",
              "default": "3d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"y_axis\": [47968.54, 48000.00, 48031.46], // Y-axis price levels\n    \"liquidation_leverage_data\": [\n      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation amount in USD]\n      [6, 123, 318624.82],\n      [7, 122, 1527940.12]\n    ],\n    \"price_candlesticks\": [\n      [\n        1722676500, // Timestamp (seconds)\n        \"61486\",    // Open price\n        \"61596.4\",  // High price\n        \"61434.4\",  // Low price\n        \"61539.9\",  // Close price\n        \"63753192.1129\" // Trading volume (USD)\n      ],\n      [\n        1722676800,\n        \"61539.9\",\n        \"61610.0\",\n        \"61480.0\",\n        \"61590.5\",\n        \"42311820.8720\"\n      ]\n    ]\n  }\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Liquidation Heatmap Model1

This endpoint provides aggregated liquidation levels on a heatmap chart, calculated based on market data and liquidation leverage levels.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "y_axis": [47968.54, 48000.00, 48031.46], // Y-axis price levels
    "liquidation_leverage_data": [
      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation leverage]
      [6, 123, 318624.82],
      [7, 122, 1527940.12]
    ],
    "price_candlesticks": [
      [
        1722676500, // Timestamp (seconds)
        "61486",    // Open price
        "61596.4",  // High price
        "61434.4",  // Low price
        "61539.9",  // Close price
        "63753192.1129" // Trading volume (USD)
      ],
      [
        1722676800,
        "61539.9",
        "61610.0",
        "61480.0",
        "61590.5",
        "42311820.8720"
      ]
    ]
  }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/aggregated-heatmap/model1": {
      "get": {
        "summary": "Liquidation Aggregated Heatmap",
        "description": "This API presents aggregated liquidation levels on the chart, calculated from market data and various leverage amounts.",
        "operationId": "liquidation-aggregate-heatmap",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for data aggregation. Supported values: 12h, 24h, 3d, 7d, 30d, 90d, 180d, 1y.",
            "schema": {
              "type": "string",
              "default": "3d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"y_axis\": [47968.54, 48000.00, 48031.46], // Y-axis price levels\n    \"liquidation_leverage_data\": [\n      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation amount in USD]\n      [6, 123, 318624.82],\n      [7, 122, 1527940.12]\n    ],\n    \"price_candlesticks\": [\n      [\n        1722676500, // Timestamp (seconds)\n        \"61486\",    // Open price\n        \"61596.4\",  // High price\n        \"61434.4\",  // Low price\n        \"61539.9\",  // Close price\n        \"63753192.1129\" // Trading volume (USD)\n      ],\n      [\n        1722676800,\n        \"61539.9\",\n        \"61610.0\",\n        \"61480.0\",\n        \"61590.5\",\n        \"42311820.8720\"\n      ]\n    ]\n  }\n}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Liquidation Heatmap Model2

This endpoint provides aggregated liquidation levels on a heatmap chart, calculated based on market data and liquidation leverage levels.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "y_axis": [47968.54, 48000.00, 48031.46], // Y-axis price levels
    "liquidation_leverage_data": [
      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation leverage]
      [6, 123, 318624.82],
      [7, 122, 1527940.12]
    ],
    "price_candlesticks": [
      [
        1722676500, // Timestamp (seconds)
        "61486",    // Open price
        "61596.4",  // High price
        "61434.4",  // Low price
        "61539.9",  // Close price
        "63753192.1129" // Trading volume (USD)
      ],
      [
        1722676800,
        "61539.9",
        "61610.0",
        "61480.0",
        "61590.5",
        "42311820.8720"
      ]
    ]
  }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/aggregated-heatmap/model2": {
      "get": {
        "summary": "Liquidation Aggregated Heatmap Model2",
        "description": "This API presents aggregated liquidation levels on the chart, calculated from market data and various leverage amounts.",
        "operationId": "liquidation-aggregate-heatmap-model2",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for data aggregation. Supported values: 12h, 24h, 3d, 7d, 30d, 90d, 180d, 1y.",
            "schema": {
              "type": "string",
              "default": "3d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"y_axis\": [47968.54, 48000.00, 48031.46], // Y-axis price levels\n    \"liquidation_leverage_data\": [\n      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation amount in USD]\n      [6, 123, 318624.82],\n      [7, 122, 1527940.12]\n    ],\n    \"price_candlesticks\": [\n      [\n        1722676500, // Timestamp (seconds)\n        \"61486\",    // Open price\n        \"61596.4\",  // High price\n        \"61434.4\",  // Low price\n        \"61539.9\",  // Close price\n        \"63753192.1129\" // Trading volume (USD)\n      ],\n      [\n        1722676800,\n        \"61539.9\",\n        \"61610.0\",\n        \"61480.0\",\n        \"61590.5\",\n        \"42311820.8720\"\n      ]\n    ]\n  }\n}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Liquidation Heatmap Model3

This endpoint provides aggregated liquidation levels on a heatmap chart, calculated based on market data and liquidation leverage levels.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "y_axis": [47968.54, 48000.00, 48031.46], // Y-axis price levels
    "liquidation_leverage_data": [
      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation leverage]
      [6, 123, 318624.82],
      [7, 122, 1527940.12]
    ],
    "price_candlesticks": [
      [
        1722676500, // Timestamp (seconds)
        "61486",    // Open price
        "61596.4",  // High price
        "61434.4",  // Low price
        "61539.9",  // Close price
        "63753192.1129" // Trading volume (USD)
      ],
      [
        1722676800,
        "61539.9",
        "61610.0",
        "61480.0",
        "61590.5",
        "42311820.8720"
      ]
    ]
  }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/aggregated-heatmap/model3": {
      "get": {
        "summary": "Liquidation Aggregated Heatmap Model3",
        "description": "This API presents aggregated liquidation levels on the chart, calculated from market data and various leverage amounts.",
        "operationId": "liquidation-aggregated-heatmap-model3",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for data aggregation. Supported values: 12h, 24h, 3d, 7d, 30d, 90d, 180d, 1y.",
            "schema": {
              "type": "string",
              "default": "3d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"y_axis\": [47968.54, 48000.00, 48031.46], // Y-axis price levels\n    \"liquidation_leverage_data\": [\n      [5, 124, 2288867.26], // Each array: [X-axis index, Y-axis index, liquidation amount in USD]\n      [6, 123, 318624.82],\n      [7, 122, 1527940.12]\n    ],\n    \"price_candlesticks\": [\n      [\n        1722676500, // Timestamp (seconds)\n        \"61486\",    // Open price\n        \"61596.4\",  // High price\n        \"61434.4\",  // Low price\n        \"61539.9\",  // Close price\n        \"63753192.1129\" // Trading volume (USD)\n      ],\n      [\n        1722676800,\n        \"61539.9\",\n        \"61610.0\",\n        \"61480.0\",\n        \"61590.5\",\n        \"42311820.8720\"\n      ]\n    ]\n  }\n}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Liquidation Map

This endpoint provides a mapped visualization of liquidation events for trading pairs, calculated based on market data and liquidation leverage levels.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": 
  {
    "data": 
    {
      "48935": //liquidation price
      [
        [
          48935,//liquidation price
          1579370.77,//Liquidation Level
          25,//Leverage Ratio
          null
        ]
      ],
      ...  
    }
  }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/map": {
      "get": {
        "summary": "Liquidation Map",
        "description": "This API presents and maps liquidation events based on market data and diverse leverage amounts",
        "operationId": "liquidation-map",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for data aggregation. Supported values: 1d, 7d, 30d.",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Liquidation Map

This endpoint provides a mapped visualization of aggregated liquidation events for coins, calculated based on market data and liquidation leverage levels.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": 
  {
    "data": 
    {
      "48935": //liquidation price
      [
        [
          48935,//liquidation price
          1579370.77,//Liquidation Level
          null,
          null
        ]
      ],
      ...  
    }
  }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/aggregated-map": {
      "get": {
        "summary": "Liquidation Aggregated Map",
        "description": "This API presents and maps liquidation events based on market data and diverse leverage amounts",
        "operationId": "liquidation-aggregated-map",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for data aggregation. Supported values: 1d, 7d, 30d.",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Liquidation Max Pain

This endpoint provides key liquidation “max-pain” price for major cryptocurrencies, indicating potential pressure zones between current and liquidation prices.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "symbol": "BTC",
      "price": 110625.1, //symbol price
      "long_max_pain_liq_level": 75677278.26,//long max pain liquidation level
      "long_max_pain_liq_price": 113046.71, //long max pain luquidation price
      "short_max_pain_liq_level": 44617473.19,
      "short_max_pain_liq_price": 109748.37
    
    {
      "symbol": "ETH",
      "price": 3914.14,
      "long_max_pain_liq_level": 34406421.23,
      "long_max_pain_liq_price": 3955.722,
      "short_max_pain_liq_level": 44375943.61,
      "short_max_pain_liq_price": 3820.002
    },
    {
      "symbol": "SOL",
      "price": 195.1,
      "long_max_pain_liq_level": 12467317.12,
      "long_max_pain_liq_price": 199.468,
      "short_max_pain_liq_level": 12927647.29,
      "short_max_pain_liq_price": 190.186
    },
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/liquidation/max-pain": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesliquidationmax-pain",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "range",
            "schema": {
              "type": "string",
              "default": "24h"
            },
            "description": "Time interval for data aggregation. Supported values: 12h, 24h, 48h, 3d, 7d, 14d, 30d"
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Orderbook Bid&Ask(±range)

This endpoint provides historical data of the order book for futures trading, including total bid/ask volumes within a specific price range.

***Cache / Update Frequency:*** every 5 seconds for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "bids_usd": 81639959.9338,        // Total long position amount (USD)
      "bids_quantity": 1276.645,        // Total long quantity
      "asks_usd": 78533053.6862,        // Total short position amount (USD)
      "asks_quantity": 1217.125,        // Total short quantity
      "time": 1714003200000             // Timestamp (in milliseconds)
    },
    {
      "bids_usd": 62345879.8821,
      "bids_quantity": 980.473,
      "asks_usd": 65918423.4715,
      "asks_quantity": 1021.644,
      "time": 1714089600000
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/orderbook/ask-bids-history": {
      "get": {
        "summary": "Orderbook Bid&Ask(±range)",
        "description": "The API retrieves historical data of the order book for futures trading.(https://www.coinglass.com/pro/depth-delta)",
        "operationId": "futures-orderbook-history",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Check supported pairs through the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "100"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": false,
            "description": "Depth percentage (e.g., 0.25, 0.5, 0.75, 1, 2, 3, 5, 10).",
            "schema": {
              "type": "string",
              "default": "1"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"bids_usd\": 81639959.9338,        // Total long position amount (USD)\n      \"bids_quantity\": 1276.645,        // Total long quantity\n      \"asks_usd\": 78533053.6862,        // Total short position amount (USD)\n      \"asks_quantity\": 1217.125,        // Total short quantity\n      \"time\": 1714003200000             // Timestamp (in milliseconds)\n    },\n    {\n      \"bids_usd\": 62345879.8821,\n      \"bids_quantity\": 980.473,\n      \"asks_usd\": 65918423.4715,\n      \"asks_quantity\": 1021.644,\n      \"time\": 1714089600000\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Aggregated Orderbook Bid&Ask(±range)

This endpoint provides historical data of the aggregated order book for futures trading, including total bid/ask volumes within a specific price range.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "aggregated_bids_usd": 12679537.0806,         // Aggregated long amount (USD)
      "aggregated_bids_quantity": 197.99861,        // Aggregated long quantity
      "aggregated_asks_usd": 10985519.9268,         // Aggregated short amount (USD)
      "aggregated_asks_quantity": 170.382,          // Aggregated short quantity
      "time": 1714003200000                         // Timestamp (milliseconds)
    },
    {
      "aggregated_bids_usd": 18423845.1947,
      "aggregated_bids_quantity": 265.483,
      "aggregated_asks_usd": 17384271.5521,
      "aggregated_asks_quantity": 240.785,
      "time": 1714089600000
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/orderbook/aggregated-ask-bids-history": {
      "get": {
        "summary": "Aggregated Orderbook Bid&Ask(±range)",
        "description": "The API retrieves historical data of the aggregated order book for futures trading.(https://www.coinglass.com/pro/depth-delta)",
        "operationId": "futures-aggregated-orderbook-history",
        "parameters": [
          {
            "name": "exchange_list",
            "in": "query",
            "required": true,
            "description": "List of exchange names to retrieve data from (e.g., 'ALL', or 'Binance, OKX, Bybit')",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": 500
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": false,
            "description": "Depth percentage (e.g., 0.25, 0.5, 0.75, 1, 2, 3, 5, 10).",
            "schema": {
              "type": "string",
              "default": "1"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"aggregated_bids_usd\": 12679537.0806,         // Aggregated long amount (USD)\n      \"aggregated_bids_quantity\": 197.99861,        // Aggregated long quantity\n      \"aggregated_asks_usd\": 10985519.9268,         // Aggregated short amount (USD)\n      \"aggregated_asks_quantity\": 170.382,          // Aggregated short quantity\n      \"time\": 1714003200000                         // Timestamp (milliseconds)\n    },\n    {\n      \"aggregated_bids_usd\": 18423845.1947,\n      \"aggregated_bids_quantity\": 265.483,\n      \"aggregated_asks_usd\": 17384271.5521,\n      \"aggregated_asks_quantity\": 240.785,\n      \"time\": 1714089600000\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Orderbook Heatmap

This endpoint provides historical order book depth data for futures trading, supporting heatmap visualization.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
    "code": "0",
    "msg": "success",
    "data": [
        [
            1723611600,
            [
                [
                    56420, //Price
                    4.777 //Quantity
                ],
                [
                    40300,
                    2.191
                ]
            ],
            [
                [
                    56420,
                    4.777
                ],
                [
                    40300,
                    2.191
                ]
            ]
        ]
    ],
    "success": true
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/orderbook/history": {
      "get": {
        "summary": "Orderbook Heatmap",
        "description": "The API retrieves historical data of the order book for futures trading.",
        "operationId": "orderbook-heatmap",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time intervals for data aggregation. Supported values: 1m、3m、5m、15m、30m、1h、4h、6h、8h、12h、1d.",
            "schema": {
              "type": "string",
              "default": "1h"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": true,
            "description": "Number of results per request. Default: 100, Maximum: 100.   Historical range – 1m: 3 days, 5m: 15 days, others: 150 days.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "1"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1723625037000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1723626037000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Large Open Orders (Order Book)

This endpoint provides large open limit orders from the current order book for futures trading.(thresholds: BTC ≥ 1M, ETH ≥ 500K, Other ≥ 50K)

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data":[
  {
    "id": 2868159989,
    "exchange_name": "Binance",            // Exchange name
    "symbol": "BTCUSDT",                   // Trading pair
    "base_asset": "BTC",                   // Base asset
    "quote_asset": "USDT",                 // Quote asset

    "price": 56932,                  // Order price
    "start_time": 1722964242000,           // Order start time (ms)
    "start_quantity": 28.39774,            // Initial order quantity
    "start_usd_value": 1616740.1337,       // Initial USD value

    "current_quantity": 18.77405,          // Current remaining quantity
    "current_usd_value": 1068844.21,       // Current USD value
    "current_time": 1722964272000,         // Current time (ms)

    "executed_volume": 0,                  // Executed volume
    "executed_usd_value": 0,               // Executed USD value
    "trade_count": 0,                      // Number of trades

    "order_side": 2,                       // Order side: 1 - Sell, 2 - Buy
    "order_state": 1                       // Order state: 1 - Open, 2 - Filled, 3      - Canceled
    }
   ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/orderbook/large-limit-order": {
      "get": {
        "summary": "Large Orderbook",
        "description": "The API retrieves large open orders from the current order book for futures trading.",
        "operationId": "large-orderbook",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pair via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "[\n  {\n    \"id\": 2868159989,\n    \"exchange_name\": \"Binance\",            // Exchange name\n    \"symbol\": \"BTCUSDT\",                   // Trading pair\n    \"base_asset\": \"BTC\",                   // Base asset\n    \"quote_asset\": \"USDT\",                 // Quote asset\n\n    \"price\": 56932,                  // Order price\n    \"start_time\": 1722964242000,           // Order start time (ms)\n    \"start_quantity\": 28.39774,            // Initial order quantity\n    \"start_usd_value\": 1616740.1337,       // Initial USD value\n\n    \"current_quantity\": 18.77405,          // Current remaining quantity\n    \"current_usd_value\": 1068844.21,       // Current USD value\n    \"current_time\": 1722964272000,         // Current time (ms)\n\n    \"executed_volume\": 0,                  // Executed volume\n    \"executed_usd_value\": 0,               // Executed USD value\n    \"trade_count\": 0,                      // Number of trades\n\n    \"order_side\": 2,                       // Order side: 1 - Sell, 2 - Buy\n    \"order_state\": 1                       // Order state: 1 - Open, 2 - Filled, 3 - Canceled\n  }\n]\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Large Open Orders (Order Book History)

This endpoint provides completed historical large limit orders from the order book for futures trading (thresholds: BTC ≥ 1M, ETH ≥ 500K, Other ≥ 50K)

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "id": 2895605135,
      "exchange_name": "Binance",               // Exchange name
      "symbol": "BTCUSDT",                      // Trading pair
      "base_asset": "BTC",                      // Base asset
      "quote_asset": "USDT",                    // Quote asset
      "price": 89205.9,                         // Order price
      "start_time": 1745287309000,              // Order start time (milliseconds)
      "start_quantity": 25.779,                 // Initial order quantity
      "start_usd_value": 2299638.8961,          // Initial order value (USD)
      "current_quantity": 25.779,               // Remaining quantity
      "current_usd_value": 2299638.8961,        // Remaining value (USD)
      "current_time": 1745287309000,            // Current timestamp (milliseconds)
      "executed_volume": 0,                     // Executed volume
      "executed_usd_value": 0,                  // Executed value (USD)
      "trade_count": 0,                         // Number of trades executed
      "order_side": 1,                          // Order side: 1 = Sell, 2 = Buy
      "order_state": 2,                         // Order state: 0 = Not started, 1 = Open, 2 = Filled, 3 = Cancelled
      "order_end_time": 1745287328000           // Order end time (milliseconds)
    }
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/orderbook/large-limit-order-history": {
      "get": {
        "summary": "Large Orderbook History",
        "description": "The API retrieves completed historical large orders from the order book for futures trading",
        "operationId": "large-orderbook-history",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Check supported pairs through the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": true,
            "description": "Start timestamp in milliseconds (e.g., 1723625037000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": true,
            "description": "End timestamp in milliseconds (e.g., 1723626037000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "state",
            "in": "query",
            "required": true,
            "description": "Status of the order —  1for ''In Progress''  2 for \"Finish\"  3 for \"Revoke\"",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "1"
            }
          }
        ],
        "deprecated": false,
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "application/json": {
                "examples": {
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"id\": 2895605135,\n      \"exchange_name\": \"Binance\",               // Exchange name\n      \"symbol\": \"BTCUSDT\",                      // Trading pair\n      \"base_asset\": \"BTC\",                      // Base asset\n      \"quote_asset\": \"USDT\",                    // Quote asset\n      \"price\": 89205.9,                         // Order price\n      \"start_time\": 1745287309000,              // Order start time (milliseconds)\n      \"start_quantity\": 25.779,                 // Initial order quantity\n      \"start_usd_value\": 2299638.8961,          // Initial order value (USD)\n      \"current_quantity\": 25.779,               // Remaining quantity\n      \"current_usd_value\": 2299638.8961,        // Remaining value (USD)\n      \"current_time\": 1745287309000,            // Current timestamp (milliseconds)\n      \"executed_volume\": 0,                     // Executed volume\n      \"executed_usd_value\": 0,                  // Executed value (USD)\n      \"trade_count\": 0,                         // Number of trades executed\n      \"order_side\": 1,                          // Order side: 1 = Sell, 2 = Buy\n      \"order_state\": 2,                         // Order state: 0 = Not started, 1 = Open, 2 = Filled, 3 = Cancelled\n      \"order_end_time\": 1745287328000           // Order end time (milliseconds)\n    }\n    ....\n  ]\n}\n"
                  }
                }
              }
            }
          }
        }
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Hyperliquid Whale Alert

This endpoint provides real-time whale alerts on Hyperliquid, highlighting positions with a notional value over $1 million.(Returns up to approximately 200 most recent records)

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

<br />

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "user": "0x3fd4444154242720c0d0c61c74a240d90c127d33", // User address
      "symbol": "ETH",                                     // Symbol
      "position_size": 12700,                              // Position size (positive: long, negative: short)
      "entry_price": 1611.62,                              // Entry price
      "liq_price": 527.2521,                               // Liquidation price
      "position_value_usd": 21003260,                      // Position value (USD)
      "position_action": 2,                                // Position action type (1: open, 2: close)
      "create_time": 1745219517000                         // Entry time (timestamp in milliseconds)
    },
    {
      "user": "0x1cadadf0e884ac5527ae596a4fc1017a4ffd4e2c",
      "symbol": "BTC",
      "position_size": 33.54032,
      "entry_price": 87486.2,
      "liq_price": 44836.8126,
      "position_value_usd": 2936421.4757,
      "position_action": 2,
      "create_time": 1745219477000
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/hyperliquid/whale-alert": {
      "get": {
        "summary": "Hyperliquid Whale Alert",
        "description": "This API retrieves real-time whale alerts on Hyperliquid, and position value over $1M.",
        "operationId": "hyperliquid-whale-alert",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"user\": \"0x3fd4444154242720c0d0c61c74a240d90c127d33\", // User address\n      \"symbol\": \"ETH\",                                     // Symbol\n      \"position_size\": 12700,                              // Position size (positive: long, negative: short)\n      \"entry_price\": 1611.62,                              // Entry price\n      \"liq_price\": 527.2521,                               // Liquidation price\n      \"position_value_usd\": 21003260,                      // Position value (USD)\n      \"position_action\": 2,                                // Position action type (1: open, 2: close)\n      \"create_time\": 1745219517000                         // Entry time (timestamp in milliseconds)\n    },\n    {\n      \"user\": \"0x1cadadf0e884ac5527ae596a4fc1017a4ffd4e2c\",\n      \"symbol\": \"BTC\",\n      \"position_size\": 33.54032,\n      \"entry_price\": 87486.2,\n      \"liq_price\": 44836.8126,\n      \"position_value_usd\": 2936421.4757,\n      \"position_action\": 2,\n      \"create_time\": 1745219477000\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Hyperliquid Whale Position

This endpoint provides whale positions on Hyperliquid with a notional value exceeding $1 million.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "user": "0x20c2d95a3dfdca9e9ad12794d5fa6fad99da44f5", // User address
      "symbol": "ETH",                                   // Token symbol
      "position_size": -44727.1273,                      // Position size (positive: long, negative: short)
      "entry_price": 2249.7,                             // Entry price
      "mark_price": 1645.8,                              // Current mark price
      "liq_price": 2358.2766,                            // Liquidation price
      "leverage": 25,                                    // Leverage
      "margin_balance": 2943581.7019,                    // Margin balance (USD)
      "position_value_usd": 73589542.5467,               // Position value (USD)
      "unrealized_pnl": 27033236.424,                    // Unrealized PnL (USD)
      "funding_fee": -3107520.7373,                      // Funding fee (USD)
      "margin_mode": "cross",                            // Margin mode (e.g., cross / isolated)
      "create_time": 1741680802000,                      // Entry time (timestamp in ms)
      "update_time": 1745219966000                       // Last updated time (timestamp in ms)
    },
    {
      "user": "0xf967239debef10dbc78e9bbbb2d8a16b72a614eb",
      "symbol": "BTC",
      "position_size": -800,
      "entry_price": 84931.3,
      "mark_price": 87427,
      "liq_price": 92263.798,
      "leverage": 15,
      "margin_balance": 4812076.3896,
      "position_value_usd": 69921600,
      "unrealized_pnl": -1976493.6819,
      "funding_fee": 14390.0346,
      "margin_mode": "isolated",
      "create_time": 1743982804000,
      "update_time": 1745219969000
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/hyperliquid/whale-position": {
      "get": {
        "summary": "Hyperliquid Whale Position",
        "description": "This API retrieves whale positions on Hyperliquid with a value over $1M.",
        "operationId": "hyperliquid-whale-position",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"user\": \"0x20c2d95a3dfdca9e9ad12794d5fa6fad99da44f5\", // User address\n      \"symbol\": \"ETH\",                                   // Token symbol\n      \"position_size\": -44727.1273,                      // Position size (positive: long, negative: short)\n      \"entry_price\": 2249.7,                             // Entry price\n      \"mark_price\": 1645.8,                              // Current mark price\n      \"liq_price\": 2358.2766,                            // Liquidation price\n      \"leverage\": 25,                                    // Leverage\n      \"margin_balance\": 2943581.7019,                    // Margin balance (USD)\n      \"position_value_usd\": 73589542.5467,               // Position value (USD)\n      \"unrealized_pnl\": 27033236.424,                    // Unrealized PnL (USD)\n      \"funding_fee\": -3107520.7373,                      // Funding fee (USD)\n      \"margin_mode\": \"cross\",                            // Margin mode (e.g., cross / isolated)\n      \"create_time\": 1741680802000,                      // Entry time (timestamp in ms)\n      \"update_time\": 1745219966000                       // Last updated time (timestamp in ms)\n    },\n    {\n      \"user\": \"0xf967239debef10dbc78e9bbbb2d8a16b72a614eb\",\n      \"symbol\": \"BTC\",\n      \"position_size\": -800,\n      \"entry_price\": 84931.3,\n      \"mark_price\": 87427,\n      \"liq_price\": 92263.798,\n      \"leverage\": 15,\n      \"margin_balance\": 4812076.3896,\n      \"position_value_usd\": 69921600,\n      \"unrealized_pnl\": -1976493.6819,\n      \"funding_fee\": 14390.0346,\n      \"margin_mode\": \"isolated\",\n      \"create_time\": 1743982804000,\n      \"update_time\": 1745219969000\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Hyperliquid Wallet Positions by Coin

This endpoint provides real-time wallet position data by coin on Hyperliquid, including user addresses, position size, margin balance, and unrealized PnL for each account.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                     // Status code (0 = success)
  "data": {
    "total_pages": 10,          // Total pages of position data
    "current_page":1,   // Current page number being returned
    "list": [
      {
        "user": "0x5b5d51203a0f9079f8aeb098a6523a13f298c060",           //User Wallet address
        "symbol": "BTC",           // Symbol
        "position_size": -2683.14, // Position size (positive = long, negative = short)
        "entry_price": 111459.6,   // Entry price
        "mark_price": 116638,      // Current price
        "liq_price": 150629.52,    // Liquidation price
        "leverage": 10,            // Leverage
        "margin_balance": 31263482.07,        // Margin balance (USD)
        "position_value_usd": 312634820.77,   // Position value (USD)
        "unrealized_pnl": -13572345.06,       // Unrealized profit/loss (USD)
        "funding_fee": -12534553.66,          // Funding fee (USD)
        "margin_mode": "cross",               // Margin mode ("cross" or "isolated")
        "create_time": 1752152867098,         // Open time (timestamp)
        "update_time": 1758162698266          // Last update (timestamp)
      }
    ]
  }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/hyperliquid/position": {
      "get": {
        "description": "",
        "operationId": "get_apihyperliquidposition",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTC"
            },
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API."
          },
          {
            "in": "query",
            "name": "current_page",
            "schema": {
              "type": "string",
              "default": "1"
            },
            "required": false,
            "description": "Current page number being returned"
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Hyperliquid Wallet Positions by Address

This endpoint provides Hyperliquid user position data, including margin summaries, withdrawable balance, and open asset positions.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": {
    "margin_summary": {
      "account_value": 179250588.896754,
      "total_ntl_pos": 679947383.29435,
      "total_raw_usd": -500696794.397596,
      "total_margin_used": 131236726.65887
    },
    "cross_margin_summary": {
      "account_value": 179250588.896754,
      "total_ntl_pos": 679947383.29435,
      "total_raw_usd": -500696794.397596,
      "total_margin_used": 131236726.65887
    },
    "cross_maintenance_margin_used": 19278725.276478,
    "withdrawable": 46429612.237884,
    "asset_positions": [
      {
        "type": "oneWay",
        "position": {
          "coin": "BTC",
          "szi": 1000,
          "leverage": {
            "type": "cross",
            "value": 5
          },
          "entry_px": 91506.7,
          "position_value": 86265000,
          "unrealized_pnl": -5643767.29312,
          "return_on_equity": -0.3083797767,
          "max_leverage": 5,
          "cum_funding": {
            "all_time": -104732.177706,
            "since_open": 87958.233078,
            "since_change": 84811.539668
          }
        }
      },
      }
    ]
  }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/hyperliquid/user-position": {
      "get": {
        "description": "",
        "operationId": "get_apihyperliquiduser-position",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "user_address",
            "schema": {
              "type": "string",
              "default": ""
            },
            "required": true,
            "description": "User Address"
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Hyperliquid Wallet Positions Distribution

This endpoint provides real-time Hyperliquid wallet position distribution data, grouped by position size tiers, including address counts, long/short position values, sentiment indicators, and profit/loss distribution.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
  {
    "group_name": "Shrimp", // position tier label
    // shrimp | fish | dolphin | apex_predator | small_whale | whale | tidal_whale | leviathan

    "all_address_count": 260180, // total addresses
    "position_address_count": 20966, // addresses with positions
    "position_address_percent": 8.06, // position address %

    "bias_score": 0.99, // long/short bias score

    "bias_remark": "very_bullish", // sentiment label
    // bearish | slightly_bearish | indecisive | bullish | very_bullish

    "minimum_amount": 0, // min position range
    "maximum_amount": 250, // max position range

    "long_position_usd": 6270051.698175, // long position value
    "short_position_usd": 2382603.196539, // short position value
    "long_position_usd_percent": 72.46, // long value %
    "short_position_usd_percent": 27.54, // short value %

    "position_usd": 8652654.894714, // total position value

    "profit_address_count": 6680, // profitable addresses
    "loss_address_count": 14276, // losing addresses
    "profit_address_percent": 31.88, // profit %
    "loss_address_percent": 68.12 // loss %
   }
  ]
}
```

<br />

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/hyperliquid/wallet/position-distribution": {
      "get": {
        "description": "",
        "operationId": "get_apihyperliquidwalletposition-distribution",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Hyperliquid Wallet PNL Distribution

This endpoint provides real-time Hyperliquid wallet PNL distribution data, grouped by PNL size tiers, including address counts, long/short position values, sentiment indicators, and profit/loss distribution.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
  {
    "group_name": "Money_Printer", // PnL tier label
    // money_printer | smart_money | grinder | humble_earner
    // exit_liquidity | semi_rekt | full_rekt | giga_rekt

    "all_address_count": 518, // total addresses
    "position_address_count": 286, // addresses with positions
    "position_address_percent": 55.22, // position address %

    "bias_score": -0.42, // long/short bias score

    "bias_remark": "bearish", // sentiment label
    // bearish | slightly_bearish | indecisive | bullish | very_bullish

    "minimum_amount": 100000, // min PnL range
    "maximum_amount": 1000000, // max PnL range

    "long_position_usd": 1624390818.866083999, // long position value
    "short_position_usd": 2374121810.5067759868, // short position value
    "long_position_usd_percent": 40.62, // long value %
    "short_position_usd_percent": 59.38, // short value %

    "position_usd": 3998512629.3728599858, // total position value

    "profit_address_count": 211, // profitable addresses
    "loss_address_count": 75, // losing addresses
    "profit_address_percent": 73.78, // profit %
    "loss_address_percent": 26.22 // loss %
    }
  ]

}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/hyperliquid/wallet/pnl-distribution": {
      "get": {
        "description": "",
        "operationId": "get_apihyperliquidwalletpnl-distribution",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Taker Buy/Sell History

This endpoint provides historical data for the long/short ratio of taker buy and sell volumes in futures markets.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "time": 1750183200000,
      "taker_buy_volume_usd": "414120141.0714",
      "taker_sell_volume_usd": "350417509.655"
    },
    {
      "time": 1750186800000,
      "taker_buy_volume_usd": "882509979.6914",
      "taker_sell_volume_usd": "808715578.4428"
    },
    {
      "time": 1750190400000,
      "taker_buy_volume_usd": "572589140.5759",
      "taker_sell_volume_usd": "571005164.3247"
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/v2/taker-buy-sell-volume/history": {
      "get": {
        "summary": "Taker Buy/Sell Ratio History",
        "description": "This API retrieves historical data for the long/short ratio of taker buy/sell volumes.",
        "operationId": "taker-buysell-volume",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741622400000, // Timestamp in milliseconds\n      \"taker_buy_volume_usd\": \"10551.033\", // Taker buy volume (USD)\n      \"taker_sell_volume_usd\": \"11308\" // Taker sell volume (USD)\n    },\n    {\n      \"time\": 1741626000000,\n      \"taker_buy_volume_usd\": \"15484.245\",\n      \"taker_sell_volume_usd\": \"16316.118\"\n    },\n    {\n      \"time\": 1741629600000,\n      \"taker_buy_volume_usd\": \"20340.501\",\n      \"taker_sell_volume_usd\": \"18977.660\"\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Taker Buy/Sell History

This endpoint provides historical data for the long/short ratio of aggregated taker buy and sell volumes for futures cryptocurrencies.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1741622400000, // Timestamp in milliseconds
      "aggregated_buy_volume_usd": 968834542.3787, // Aggregated buy volume (USD)
      "aggregated_sell_volume_usd": 1054582654.8138 // Aggregated sell volume (USD)
    },
    {
      "time": 1741626000000,
      "aggregated_buy_volume_usd": 1430620763.2041,
      "aggregated_sell_volume_usd": 1559166911.2821
    },
    {
      "time": 1741629600000,
      "aggregated_buy_volume_usd": 1897261721.0129,
      "aggregated_sell_volume_usd": 2003812276.7812
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/aggregated-taker-buy-sell-volume/history": {
      "get": {
        "summary": "Aggregated Taker Buy/Sell Volume History",
        "description": "This API retrieves historical data for the long/short ratio of aggregated taker buy/sell volumes.",
        "operationId": "aggregated-taker-buysell-volume-history",
        "parameters": [
          {
            "name": "exchange_list",
            "in": "query",
            "required": true,
            "description": "exchange_list: List of exchange names to retrieve data from (e.g., 'Binance,OKX,Bybit')",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "unit",
            "in": "query",
            "required": false,
            "description": "Unit for the returned data, choose between 'usd' or 'coin'.",
            "schema": {
              "type": "string",
              "default": "usd"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741622400000, // Timestamp in milliseconds\n      \"aggregated_buy_volume_usd\": 968834542.3787, // Aggregated buy volume (USD)\n      \"aggregated_sell_volume_usd\": 1054582654.8138 // Aggregated sell volume (USD)\n    },\n    {\n      \"time\": 1741626000000,\n      \"aggregated_buy_volume_usd\": 1430620763.2041,\n      \"aggregated_sell_volume_usd\": 1559166911.2821\n    },\n    {\n      \"time\": 1741629600000,\n      \"aggregated_buy_volume_usd\": 1897261721.0129,\n      \"aggregated_sell_volume_usd\": 2003812276.7812\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Footprint History (90d)

This endpoint provides historical footprint chart data for futures markets, including buy and sell volumes at each price level.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",  // code (0 = success)
  "data": [
    [
      1757808000,  // Timestamp (seconds)
      [
        [
          115765,        // Price start
          115770,        // Price end
          3.223,         // Taker buy volume 
          9.906,         // Taker sell volume 
          373118.1958,   // Taker buy volume (quote currency)
          1146773.5391,  // Taker sell volume (quote currency)
          373118.1958,   // Taker buy volume (USDT)
          1146773.5391,  // Taker sell volume (USDT)
          193,           // Taker buy trade count
          153            // Taker sell trade count
        ],
        [
          115770,
          115775,
          3.315,         // Taker buy volume
          0.528,         // Taker sell volume
          383782.5569,   // Taker buy volume (quote currency)
          61127.0686,    // Taker sell volume (quote currency)
          383782.5569,   // Taker buy volume (USDT)
          61127.0686,    // Taker sell volume (USDT)
          40,            // Taker buy trade count
          64             // Taker sell trade count
        ]
      ]
    ]
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/volume/footprint-history": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesvolumefootprint-history",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "required": true,
            "description": "Futures exchange names (Supported Binance, OKX,Bybit,Hyperliquid)"
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API."
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "required": true,
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w"
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer"
            },
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000"
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Cumulative Volume Delta (CVD)

This endpoint provides historical Cumulative Volume Delta (CVD) data for a single futures exchange trading pair, including taker buy and sell volumes over time.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "time": 1762254000000,
      "taker_buy_vol": 350281007.0211,
      "taker_sell_vol": 325339470.9493,
      "cum_vol_delta": 24941536.0718
    },
    {
      "time": 1762257600,
      "taker_buy_vol": 286399814.1275,
      "taker_sell_vol": 347409544.4937,
      "cum_vol_delta": -36068194.2944
    },
    {
      "time": 1762261200,
      "taker_buy_vol": 299952362.4807,
      "taker_sell_vol": 323978642.5934,
      "cum_vol_delta": -60094474.4071
    },
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/cvd/history": {
      "get": {
        "description": "",
        "operationId": "get_apifuturescvdhistory",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API."
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API."
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per request. Default: 1000, Maximum: 1000",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).  The starting timestamp from which CVD calculation begins."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Aggregated Cumulative Volume Delta (CVD)

This endpoint provides historical CVD data for a single cryptocurrency within one futures exchange, aggregated across multiple trading pairs.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "time": 1762254000000,
      "agg_taker_buy_vol": 461937243.0899,
      "agg_taker_sell_vol": 415687343.2719,
      "cum_vol_delta": 46249899.818
    },
    {
      "time": 1762257600,
      "agg_taker_buy_vol": 390296231.4588,
      "agg_taker_sell_vol": 469137635.9107,
      "cum_vol_delta": -32591504.6339
    },
    {
      "time": 1762261200,
      "agg_taker_buy_vol": 461378798.1884,
      "agg_taker_sell_vol": 450407935.7885,
      "cum_vol_delta": -21620642.234
    },
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/aggregated-cvd/history": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesaggregated-cvdhistory",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange_list",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "required": true,
            "description": "Comma-separated exchange names (e.g., \"binance, okx, bybit\"). Retrieve supported exchanges via the 'supported-exchange-pairs' API."
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTC"
            },
            "required": true,
            "description": "Trading pair (e.g., BTC). Retrieve supported coins via the 'support-coins' API."
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "required": true,
            "description": "Time interval for data aggregation.Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w"
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per request.Default: 1000, Maximum: 4500",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).   The starting timestamp from which CVD calculation begins."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "string"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "unit",
            "schema": {
              "type": "string"
            },
            "description": "Unit for the returned data, choose between 'usd' or 'coin'.  Default: 'usd'"
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin NetFlow

This endpoint provides coin net flow data for futures.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "symbol": "BTC",
      "taker_buy_volume_usd_5m": 23817063.00355,
      "taker_sell_volume_usd_5m": 14688850.4490948,
      "net_flow_usd_5m": 9128212.5544552,
      "taker_buy_volume_usd_15m": 64458138.15245,
      "taker_sell_volume_usd_15m": 56267852.8582948,
      "net_flow_usd_15m": 8190285.2941552,
      "taker_buy_volume_usd_30m": 152744538.92745,
      "taker_sell_volume_usd_30m": 122661161.6758948,
      "net_flow_usd_30m": 30083377.2515552,
      "taker_buy_volume_usd_1h": 440544708.75065,
      "taker_sell_volume_usd_1h": 326579508.8264948,
      "net_flow_usd_1h": 113965199.9241552,
      "taker_buy_volume_usd_2h": 762982613.25415,
      "taker_sell_volume_usd_2h": 579323636.6009948,
      "net_flow_usd_2h": 183658976.6531552,
      "taker_buy_volume_usd_4h": 2083240736.38015,
      "taker_sell_volume_usd_4h": 1464050013.7042947,
      "net_flow_usd_4h": 619190722.6758552,
      "taker_buy_volume_usd_6h": 2811782257.79735,
      "taker_sell_volume_usd_6h": 2115918461.0476947,
      "net_flow_usd_6h": 695863796.7496552,
      "taker_buy_volume_usd_8h": 5569645388.97045,
      "taker_sell_volume_usd_8h": 4908424264.731495,
      "net_flow_usd_8h": 661221124.2389553,
      "taker_buy_volume_usd_12h": 9808385961.73665,
      "taker_sell_volume_usd_12h": 9239720429.892195,
      "net_flow_usd_12h": 568665531.8444552,
      "taker_buy_volume_usd_24h": 15783807234.40935,
      "taker_sell_volume_usd_24h": 15888011086.572395,
      "net_flow_usd_24h": -104203852.1630448,
      "taker_buy_volume_usd_7d": 98531427734.15463,
      "taker_sell_volume_usd_7d": 97358408204.01096,
      "net_flow_usd_1w": 1173019530.1436665,
      "taker_buy_volume_usd_15d": 173153061928.49524,
      "taker_sell_volume_usd_15d": 172364751943.40836,
      "net_flow_usd_15d": 788309985.0868665,
      "taker_buy_volume_usd_30d": 423872219745.3059,
      "taker_sell_volume_usd_30d": 427388634817.09235,
      "net_flow_usd_30d": -3516415071.7864337,
      "market_cap": 1823476500360.4873
    },
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/netflow-list": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesnetflow-list",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "per_page",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per page."
          },
          {
            "in": "query",
            "name": "page",
            "schema": {
              "type": "integer"
            },
            "description": "Page number for pagination, default: 1."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Supported Coins

This endpoint allows you to query all the supported spot coins on CoinGlass.

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    "BTC",
    "ETH",
    "USDT",
    "BNB",
    "SOL",
    "USDC",
    ...
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/supported-coins": {
      "get": {
        "summary": "Supported Coins",
        "description": "Check the supported coins in this API documentation",
        "operationId": "spot-supported-coins",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Suported Exchange and Pairs

This endpoint allows you to query all supported spot trading exchanges and their corresponding trading pairs on CoinGlass.

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "Binance": [ // exchange name
      {
        "instrument_id": "BTCUSD_USDT",// Spot pair
        "base_asset": "BTC",// base asset
        "quote_asset": "USDT"// quote asset
      },
      {
        "instrument_id": "ETHUSD_USDT",
        "base_asset": "ETH",
        "quote_asset": "USDT"
      },
      ....
      ],
    "Bitget": [
      {
        "instrument_id": "AAVE:USD",
        "base_asset": "AAVE",
        "quote_asset": "USD"
      },
      {
        "instrument_id": "ADAUSD",
        "base_asset": "ADA",
        "quote_asset": "USD"
      },
      ...
      ]
      ...
   }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/supported-exchange-pairs": {
      "get": {
        "summary": "Suported Exchange and Pairs",
        "description": "Check the supported exchange and trading pairs in the API documentation",
        "operationId": "spot-suported-exchange-pairs",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"Binance\": [ // exchange name\n      {\n        \"instrument_id\": \"BTCUSD_USDT\",// Spot pair\n        \"base_asset\": \"BTC\",// base asset\n        \"quote_asset\": \"USDT\"// quote asset\n      },\n      {\n        \"instrument_id\": \"ETHUSD_USDT\",\n        \"base_asset\": \"ETH\",\n        \"quote_asset\": \"USDT\"\n      },\n      ....\n      ],\n    \"Bitget\": [\n      {\n        \"instrument_id\": \"AAVE:USD\",\n        \"base_asset\": \"AAVE\",\n        \"quote_asset\": \"USD\"\n      },\n      {\n        \"instrument_id\": \"ADAUSD\",\n        \"base_asset\": \"ADA\",\n        \"quote_asset\": \"USD\"\n      },\n      ...\n      ]\n      ...\n   }\n}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coins Markets

This endpoint provides performance-related metrics for all available spot coins

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0", 
  "msg": "success", 
  "data": [
    {
      "symbol": "BTC", // Token symbol, e.g., BTC for Bitcoin
      "current_price": 87500, // Current price in USD

      "market_cap": 1735007745495.3037, // Market capitalization in USD

      // Price changes in USD over various time intervals
      "price_change_5m": 101.5, // Price change in last 5 minutes
      "price_change_15m": 46.18, // Price change in last 15 minutes
      "price_change_30m": -77.22, // Price change in last 30 minutes
      "price_change_1h": 12.56, // Price change in last 1 hour
      "price_change_4h": 147.75, // Price change in last 4 hours
      "price_change_12h": 147.75, // Price change in last 12 hours
      "price_change_24h": 2799.99, // Price change in last 24 hours
      "price_change_1w": 2989.69, // Price change in last 1 week

      // Price changes in percentage over various time intervals
      "price_change_percent_5m": 0.12, // % change in last 5 minutes
      "price_change_percent_15m": 0.05, // % change in last 15 minutes
      "price_change_percent_30m": -0.09, // % change in last 30 minutes
      "price_change_percent_1h": 0.01, // % change in last 1 hour
      "price_change_percent_4h": 0.17, // % change in last 4 hours
      "price_change_percent_12h": 0.17, // % change in last 12 hours
      "price_change_percent_24h": 3.31, // % change in last 24 hours
      "price_change_percent_1w": 3.54, // % change in last 1 week

      // Total trading volume in USD over various time intervals
      "volume_usd_1h": 129491564.6994, // Total volume in last 1 hour
      "volume_usd_5m": 11056683.8336, // Total volume in last 5 minutes
      "volume_usd_15m": 50625331.2542, // Total volume in last 15 minutes
      "volume_usd_30m": 80070296.0794, // Total volume in last 30 minutes
      "volume_usd_4h": 580775143.5162, // Total volume in last 4 hours
      "volume_usd_12h": 2663308247.353, // Total volume in last 12 hours
      "volume_usd_24h": 3719093876.3834, // Total volume in last 24 hours
      "volume_usd_1w": 16801739001.0272, // Total volume in last 1 week

      // Trading volume change in USD compared to the previous same interval
      "volume_change_usd_1h": -35317032.6336,
      "volume_change_usd_5m": -110911976.2243,
      "volume_change_usd_15m": -59017725.7105,
      "volume_change_usd_30m": -39864985.2519,
      "volume_change_usd_4h": -1084757627.3629,
      "volume_change_usd_12h": 1624238611.116,
      "volume_change_usd_24h": 1967797576.5416,
      "volume_change_usd_1w": -23396586539.5365,

      // Percentage change in trading volume over various time intervals
      "volume_change_percent_1h": -21.43,
      "volume_change_percent_5m": -90.93,
      "volume_change_percent_15m": -53.83,
      "volume_change_percent_30m": -33.24,
      "volume_change_percent_4h": -65.13,
      "volume_change_percent_12h": 156.32,
      "volume_change_percent_24h": 112.36,
      "volume_change_percent_1w": 3.54,

      // Buy-side trading volume in USD (aggressive buy orders)
      "buy_volume_usd_1h": 55687151.2164,
      "buy_volume_usd_5m": 4634327.6087,
      "buy_volume_usd_15m": 20222399.059,
      "buy_volume_usd_30m": 33140975.4441,
      "buy_volume_usd_4h": 278174843.6339,
      "buy_volume_usd_12h": 1410854413.4688,
      "buy_volume_usd_24h": 1923920264.0666,
      "buy_volume_usd_1w": 8116673333.4846,

      // Sell-side trading volume in USD (aggressive sell orders)
      "sell_volume_usd_1h": 73804413.4829,
      "sell_volume_usd_5m": 6422356.2248,
      "sell_volume_usd_15m": 30402932.1951,
      "sell_volume_usd_30m": 46929320.6352,
      "sell_volume_usd_4h": 302600299.8822,
      "sell_volume_usd_12h": 1252453833.8841,
      "sell_volume_usd_24h": 1795173612.3167,
      "sell_volume_usd_1w": 8685065667.5425,

      // Net flow (buy volume - sell volume), representing market sentiment
      "volume_flow_usd_1h": -18117262.2665,
      "volume_flow_usd_5m": -1788028.6161,
      "volume_flow_usd_15m": -10180533.1361,
      "volume_flow_usd_30m": -13788345.1911,
      "volume_flow_usd_4h": -24425456.2483,
      "volume_flow_usd_12h": 158400579.5847,
      "volume_flow_usd_24h": 128746651.7499,
      "volume_flow_usd_1w": -568392334.0579
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/coins-markets": {
      "get": {
        "summary": "Coins Markets",
        "description": "This API retrieves performance-related information for all available coins",
        "operationId": "spot-coins-markets",
        "parameters": [
          {
            "name": "per_page",
            "in": "query",
            "required": false,
            "description": " Number of results per page.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "page",
            "in": "query",
            "required": false,
            "description": "Page number for pagination, default: 1.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "1"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\", \n  \"msg\": \"success\", \n  \"data\": [\n    {\n      \"symbol\": \"BTC\", // Token symbol, e.g., BTC for Bitcoin\n      \"current_price\": 87500, // Current price in USD\n\n      \"market_cap\": 1735007745495.3037, // Market capitalization in USD\n\n      // Price changes in USD over various time intervals\n      \"price_change_5m\": 101.5, // Price change in last 5 minutes\n      \"price_change_15m\": 46.18, // Price change in last 15 minutes\n      \"price_change_30m\": -77.22, // Price change in last 30 minutes\n      \"price_change_1h\": 12.56, // Price change in last 1 hour\n      \"price_change_4h\": 147.75, // Price change in last 4 hours\n      \"price_change_12h\": 147.75, // Price change in last 12 hours\n      \"price_change_24h\": 2799.99, // Price change in last 24 hours\n      \"price_change_1w\": 2989.69, // Price change in last 1 week\n\n      // Price changes in percentage over various time intervals\n      \"price_change_percent_5m\": 0.12, // % change in last 5 minutes\n      \"price_change_percent_15m\": 0.05, // % change in last 15 minutes\n      \"price_change_percent_30m\": -0.09, // % change in last 30 minutes\n      \"price_change_percent_1h\": 0.01, // % change in last 1 hour\n      \"price_change_percent_4h\": 0.17, // % change in last 4 hours\n      \"price_change_percent_12h\": 0.17, // % change in last 12 hours\n      \"price_change_percent_24h\": 3.31, // % change in last 24 hours\n      \"price_change_percent_1w\": 3.54, // % change in last 1 week\n\n      // Total trading volume in USD over various time intervals\n      \"volume_usd_1h\": 129491564.6994, // Total volume in last 1 hour\n      \"volume_usd_5m\": 11056683.8336, // Total volume in last 5 minutes\n      \"volume_usd_15m\": 50625331.2542, // Total volume in last 15 minutes\n      \"volume_usd_30m\": 80070296.0794, // Total volume in last 30 minutes\n      \"volume_usd_4h\": 580775143.5162, // Total volume in last 4 hours\n      \"volume_usd_12h\": 2663308247.353, // Total volume in last 12 hours\n      \"volume_usd_24h\": 3719093876.3834, // Total volume in last 24 hours\n      \"volume_usd_1w\": 16801739001.0272, // Total volume in last 1 week\n\n      // Trading volume change in USD compared to the previous same interval\n      \"volume_change_usd_1h\": -35317032.6336,\n      \"volume_change_usd_5m\": -110911976.2243,\n      \"volume_change_usd_15m\": -59017725.7105,\n      \"volume_change_usd_30m\": -39864985.2519,\n      \"volume_change_usd_4h\": -1084757627.3629,\n      \"volume_change_usd_12h\": 1624238611.116,\n      \"volume_change_usd_24h\": 1967797576.5416,\n      \"volume_change_usd_1w\": -23396586539.5365,\n\n      // Percentage change in trading volume over various time intervals\n      \"volume_change_percent_1h\": -21.43,\n      \"volume_change_percent_5m\": -90.93,\n      \"volume_change_percent_15m\": -53.83,\n      \"volume_change_percent_30m\": -33.24,\n      \"volume_change_percent_4h\": -65.13,\n      \"volume_change_percent_12h\": 156.32,\n      \"volume_change_percent_24h\": 112.36,\n      \"volume_change_percent_1w\": 3.54,\n\n      // Buy-side trading volume in USD (aggressive buy orders)\n      \"buy_volume_usd_1h\": 55687151.2164,\n      \"buy_volume_usd_5m\": 4634327.6087,\n      \"buy_volume_usd_15m\": 20222399.059,\n      \"buy_volume_usd_30m\": 33140975.4441,\n      \"buy_volume_usd_4h\": 278174843.6339,\n      \"buy_volume_usd_12h\": 1410854413.4688,\n      \"buy_volume_usd_24h\": 1923920264.0666,\n      \"buy_volume_usd_1w\": 8116673333.4846,\n\n      // Sell-side trading volume in USD (aggressive sell orders)\n      \"sell_volume_usd_1h\": 73804413.4829,\n      \"sell_volume_usd_5m\": 6422356.2248,\n      \"sell_volume_usd_15m\": 30402932.1951,\n      \"sell_volume_usd_30m\": 46929320.6352,\n      \"sell_volume_usd_4h\": 302600299.8822,\n      \"sell_volume_usd_12h\": 1252453833.8841,\n      \"sell_volume_usd_24h\": 1795173612.3167,\n      \"sell_volume_usd_1w\": 8685065667.5425,\n\n      // Net flow (buy volume - sell volume), representing market sentiment\n      \"volume_flow_usd_1h\": -18117262.2665,\n      \"volume_flow_usd_5m\": -1788028.6161,\n      \"volume_flow_usd_15m\": -10180533.1361,\n      \"volume_flow_usd_30m\": -13788345.1911,\n      \"volume_flow_usd_4h\": -24425456.2483,\n      \"volume_flow_usd_12h\": 158400579.5847,\n      \"volume_flow_usd_24h\": 128746651.7499,\n      \"volume_flow_usd_1w\": -568392334.0579\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pairs Markets

This endpoint provides performance-related metrics for all available spot trading pairs

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                        
  "msg": "success",                      
  "data": [
    {
      "symbol": "BTC/USDT",                // Trading pair
      "exchange_name": "Binance",          // Exchange name
      "current_price": 87503.55,           // Current price

      "price_change_1h": 99.55,            // Price change in the past 1 hour
      "price_change_percent_1h": 0.11,     // Price change percentage in the past 1 hour
      "volume_usd_1h": 54425251.2426,      // Trading volume in the past 1 hour (USD)
      "buy_volume_usd_1h": 29304086.0661,  // Buy volume in the past 1 hour (USD)
      "sell_volume_usd_1h": 25121165.1759, // Sell volume in the past 1 hour (USD)
      "volume_change_usd_1h": -24851651.918,   // Volume change in the past 1 hour (USD)
      "volume_change_percent_1h": -31.35,  // Volume change percentage in the past 1 hour
      "net_flows_usd_1h": 4182920.8902,    // Net inflow in the past 1 hour (USD)

      "price_change_4h": 209.56,           // Price change in the past 4 hours
      "price_change_percent_4h": 0.24,     // Price change percentage in the past 4 hours
      "volume_usd_4h": 264625587.5144,     // Trading volume in the past 4 hours (USD)
      "buy_volume_usd_4h": 137768056.2376, // Buy volume in the past 4 hours (USD)
      "sell_volume_usd_4h": 126857531.2762, // Sell volume in the past 4 hours (USD)
      "volume_change_4h": -526166190.0218, // Volume change in the past 4 hours (USD)
      "volume_change_percent_4h": -66.54,  // Volume change percentage in the past 4 hours
      "net_flows_usd_4h": 10910524.9614,   // Net inflow in the past 4 hours (USD)

      "price_change_12h": 2925.55,         // Price change in the past 12 hours
      "price_change_percent_12h": 3.46,    // Price change percentage in the past 12 hours
      "volume_usd_12h": 1212930000.2011,   // Trading volume in the past 12 hours (USD)
      "buy_volume_usd_12h": 662857153.6506, // Buy volume in the past 12 hours (USD)
      "sell_volume_usd_12h": 550072846.5499, // Sell volume in the past 12 hours (USD)
      "volume_change_12h": 842092388.1946, // Volume change in the past 12 hours (USD)
      "volume_change_percent_12h": 227.08, // Volume change percentage in the past 12 hours
      "net_flows_usd_12h": 112784307.1007, // Net inflow in the past 12 hours (USD)

      "price_change_24h": 2735.79,         // Price change in the past 24 hours
      "price_change_percent_24h": 3.23,    // Price change percentage in the past 24 hours
      "volume_usd_24h": 1585522232.603,    // Trading volume in the past 24 hours (USD)
      "buy_volume_usd_24h": 843617569.7248, // Buy volume in the past 24 hours (USD)
      "sell_volume_usd_24h": 741904662.8776, // Sell volume in the past 24 hours (USD)
      "volume_change_24h": 873336140.8197, // Volume change in the past 24 hours (USD)
      "volume_change_percent_24h": 122.63, // Volume change percentage in the past 24 hours
      "net_flows_usd_24h": 101712906.8472, // Net inflow in the past 24 hours (USD)

      "price_change_1w": 3057.83,          // Price change in the past 1 week
      "price_change_percent_1w": 3.62,     // Price change percentage in the past 1 week
      "volume_usd_1w": 6808077059.7062,    // Trading volume in the past 1 week (USD)
      "buy_volume_usd_1w": 3374037733.8429, // Buy volume in the past 1 week (USD)
      "sell_volume_usd_1w": 3434039325.8627, // Sell volume in the past 1 week (USD)
      "volume_change_usd_1w": -11208235126.1193, // Volume change in the past 1 week (USD)
      "volume_change_percent_1w": -62.21,  // Volume change percentage in the past 1 week
      "net_flows_usd_1w": -60001592.0198   // Net inflow in the past 1 week (USD)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/pairs-markets": {
      "get": {
        "summary": "Pairs Markets",
        "description": "This API retrieves performance-related information for all available coins",
        "operationId": "spot-pairs-markets",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                        \n  \"msg\": \"success\",                      \n  \"data\": [\n    {\n      \"symbol\": \"BTC/USDT\",                // Trading pair\n      \"exchange_name\": \"Binance\",          // Exchange name\n      \"current_price\": 87503.55,           // Current price\n\n      \"price_change_1h\": 99.55,            // Price change in the past 1 hour\n      \"price_change_percent_1h\": 0.11,     // Price change percentage in the past 1 hour\n      \"volume_usd_1h\": 54425251.2426,      // Trading volume in the past 1 hour (USD)\n      \"buy_volume_usd_1h\": 29304086.0661,  // Buy volume in the past 1 hour (USD)\n      \"sell_volume_usd_1h\": 25121165.1759, // Sell volume in the past 1 hour (USD)\n      \"volume_change_usd_1h\": -24851651.918,   // Volume change in the past 1 hour (USD)\n      \"volume_change_percent_1h\": -31.35,  // Volume change percentage in the past 1 hour\n      \"net_flows_usd_1h\": 4182920.8902,    // Net inflow in the past 1 hour (USD)\n\n      \"price_change_4h\": 209.56,           // Price change in the past 4 hours\n      \"price_change_percent_4h\": 0.24,     // Price change percentage in the past 4 hours\n      \"volume_usd_4h\": 264625587.5144,     // Trading volume in the past 4 hours (USD)\n      \"buy_volume_usd_4h\": 137768056.2376, // Buy volume in the past 4 hours (USD)\n      \"sell_volume_usd_4h\": 126857531.2762, // Sell volume in the past 4 hours (USD)\n      \"volume_change_4h\": -526166190.0218, // Volume change in the past 4 hours (USD)\n      \"volume_change_percent_4h\": -66.54,  // Volume change percentage in the past 4 hours\n      \"net_flows_usd_4h\": 10910524.9614,   // Net inflow in the past 4 hours (USD)\n\n      \"price_change_12h\": 2925.55,         // Price change in the past 12 hours\n      \"price_change_percent_12h\": 3.46,    // Price change percentage in the past 12 hours\n      \"volume_usd_12h\": 1212930000.2011,   // Trading volume in the past 12 hours (USD)\n      \"buy_volume_usd_12h\": 662857153.6506, // Buy volume in the past 12 hours (USD)\n      \"sell_volume_usd_12h\": 550072846.5499, // Sell volume in the past 12 hours (USD)\n      \"volume_change_12h\": 842092388.1946, // Volume change in the past 12 hours (USD)\n      \"volume_change_percent_12h\": 227.08, // Volume change percentage in the past 12 hours\n      \"net_flows_usd_12h\": 112784307.1007, // Net inflow in the past 12 hours (USD)\n\n      \"price_change_24h\": 2735.79,         // Price change in the past 24 hours\n      \"price_change_percent_24h\": 3.23,    // Price change percentage in the past 24 hours\n      \"volume_usd_24h\": 1585522232.603,    // Trading volume in the past 24 hours (USD)\n      \"buy_volume_usd_24h\": 843617569.7248, // Buy volume in the past 24 hours (USD)\n      \"sell_volume_usd_24h\": 741904662.8776, // Sell volume in the past 24 hours (USD)\n      \"volume_change_24h\": 873336140.8197, // Volume change in the past 24 hours (USD)\n      \"volume_change_percent_24h\": 122.63, // Volume change percentage in the past 24 hours\n      \"net_flows_usd_24h\": 101712906.8472, // Net inflow in the past 24 hours (USD)\n\n      \"price_change_1w\": 3057.83,          // Price change in the past 1 week\n      \"price_change_percent_1w\": 3.62,     // Price change percentage in the past 1 week\n      \"volume_usd_1w\": 6808077059.7062,    // Trading volume in the past 1 week (USD)\n      \"buy_volume_usd_1w\": 3374037733.8429, // Buy volume in the past 1 week (USD)\n      \"sell_volume_usd_1w\": 3434039325.8627, // Sell volume in the past 1 week (USD)\n      \"volume_change_usd_1w\": -11208235126.1193, // Volume change in the past 1 week (USD)\n      \"volume_change_percent_1w\": -62.21,  // Volume change percentage in the past 1 week\n      \"net_flows_usd_1w\": -60001592.0198   // Net inflow in the past 1 week (USD)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Price OHLC History

This endpoint provides historical open, high, low, and close (OHLC) price data for cryptocurrencies over specified timeframes.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1741690800000,
      "open": 81808.25,//open price
      "high": 82092.34, //high price
      "low": 81400,//low price
      "close": 81720.34,//close price
      "volume_usd": 96823535.5724
    },
    {
      "time": 1741694400000,
      "open": 81720.33,
      "high": 81909.69,
      "low": 81017,
      "close": 81225.5,
      "volume_usd": 150660424.1863
    },
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/price/history": {
      "get": {
        "description": "",
        "operationId": "get_apispotpricehistory",
        "responses": {
          "200": {
            "description": "",
            "content": {
              "application/json": {
                "examples": {
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741690800000,\n      \"open\": 81808.25,//open price\n      \"high\": 82092.34, //high price\n      \"low\": 81400,//low price\n      \"close\": 81720.34,//close price\n      \"volume_usd\": 96823535.5724\n    },\n    {\n      \"time\": 1741694400000,\n      \"open\": 81720.33,\n      \"high\": 81909.69,\n      \"low\": 81017,\n      \"close\": 81225.5,\n      \"volume_usd\": 150660424.1863\n    },"
                  }
                }
              }
            }
          }
        },
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "spot exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "1h"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "string",
              "default": "10"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "string",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "string",
              "default": ""
            }
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Orderbook Bid&Ask(±range)

This endpoint provides historical data of the order book for spot trading, including total bid/ask volumes within a specific price range.

***Cache / Update Frequency:*** every 5 seconds for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "bids_usd": 81639959.9338,        // Total long position amount (USD)
      "bids_quantity": 1276.645,        // Total long quantity
      "asks_usd": 78533053.6862,        // Total short position amount (USD)
      "asks_quantity": 1217.125,        // Total short quantity
      "time": 1714003200000             // Timestamp (in milliseconds)
    },
    {
      "bids_usd": 62345879.8821,
      "bids_quantity": 980.473,
      "asks_usd": 65918423.4715,
      "asks_quantity": 1021.644,
      "time": 1714089600000
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/orderbook/ask-bids-history": {
      "get": {
        "summary": "Orderbook Bid&Ask(±range)",
        "description": "The API retrieves historical data of the order book for spot trading. (https://www.coinglass.com/pro/depth-delta)",
        "operationId": "spot-orderbook-history",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Check supported pairs through the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": " End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": false,
            "description": "Depth percentage (e.g., 0.25, 0.5, 0.75, 1, 2, 3, 5, 10).",
            "schema": {
              "type": "string",
              "default": "1"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"bids_usd\": 81639959.9338,        // Total long position amount (USD)\n      \"bids_quantity\": 1276.645,        // Total long quantity\n      \"asks_usd\": 78533053.6862,        // Total short position amount (USD)\n      \"asks_quantity\": 1217.125,        // Total short quantity\n      \"time\": 1714003200000             // Timestamp (in milliseconds)\n    },\n    {\n      \"bids_usd\": 62345879.8821,\n      \"bids_quantity\": 980.473,\n      \"asks_usd\": 65918423.4715,\n      \"asks_quantity\": 1021.644,\n      \"time\": 1714089600000\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Orderbook Bid&Ask(±range)

This endpoint provides historical data of the aggregated order book for spot trading, including total bid/ask volumes within a specific price range.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "aggregated_bids_usd": 12679537.0806,         // Aggregated long amount (USD)
      "aggregated_bids_quantity": 197.99861,        // Aggregated long quantity
      "aggregated_asks_usd": 10985519.9268,         // Aggregated short amount (USD)
      "aggregated_asks_quantity": 170.382,          // Aggregated short quantity
      "time": 1714003200000                         // Timestamp (milliseconds)
    },
    {
      "aggregated_bids_usd": 18423845.1947,
      "aggregated_bids_quantity": 265.483,
      "aggregated_asks_usd": 17384271.5521,
      "aggregated_asks_quantity": 240.785,
      "time": 1714089600000
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/orderbook/aggregated-ask-bids-history": {
      "get": {
        "summary": "Aggregated OrderBook Bid&Ask(±range)",
        "description": "The API retrieves historical data of the aggregated order book for spot trading.(https://www.coinglass.com/pro/depth-delta)",
        "operationId": "spot-aggregated-history",
        "parameters": [
          {
            "name": "exchange_list",
            "in": "query",
            "required": true,
            "description": "List of exchange names to retrieve data from (e.g., 'ALL', or 'Binance, OKX, Bybit')",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": false,
            "description": "Depth percentage (e.g., 0.25, 0.5, 0.75, 1, 2, 3, 5, 10).",
            "schema": {
              "type": "string",
              "default": "1"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"aggregated_bids_usd\": 12679537.0806,         // Aggregated long amount (USD)\n      \"aggregated_bids_quantity\": 197.99861,        // Aggregated long quantity\n      \"aggregated_asks_usd\": 10985519.9268,         // Aggregated short amount (USD)\n      \"aggregated_asks_quantity\": 170.382,          // Aggregated short quantity\n      \"time\": 1714003200000                         // Timestamp (milliseconds)\n    },\n    {\n      \"aggregated_bids_usd\": 18423845.1947,\n      \"aggregated_bids_quantity\": 265.483,\n      \"aggregated_asks_usd\": 17384271.5521,\n      \"aggregated_asks_quantity\": 240.785,\n      \"time\": 1714089600000\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Orderbook Heatmap

This endpoint provides historical order book depth data for spot trading, supporting heatmap visualization.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
    "code": "0",
    "msg": "success",
    "data": [
        [
            1723611600,
            [
                [
                    56420, //Price
                    4.777 //Quantity
                ],
                [
                    40300,
                    2.191
                ]
            ],
            [
                [
                    56420,
                    4.777
                ],
                [
                    40300,
                    2.191
                ]
            ]
        ]
    ],
    "success": true
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/orderbook/history": {
      "get": {
        "description": "",
        "operationId": "get_apispotorderbookhistory",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Spot exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time intervals for data aggregation. Supported values: 1m、3m、5m、15m、30m、1h、4h、6h、8h、12h、1d.",
            "schema": {
              "type": "string",
              "default": "1h"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 100, Maximum: 100.  Historical range – 1m: 3 days, 5m: 15 days, others: 150 days.",
            "schema": {
              "type": "string",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "string",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "string",
              "default": ""
            }
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Large Orderbook

This endpoint provides large open limit orders from the current order book for spot trading.(thresholds: BTC ≥ 350K, ETH ≥ 250K, Other ≥ 10K)

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "id": 2536823422,
      "exchange_name": "Binance",                // Exchange name
      "symbol": "BTCUSDT",                       // Trading pair
      "base_asset": "BTC",                       // Base asset
      "quote_asset": "USDT",                     // Quote asset
      "price": 20000,                            // Order price
      "start_time": 1742615617000,               // Order start time (timestamp)
      "start_quantity": 109.42454,               // Initial quantity
      "start_usd_value": 2188490.8,              // Initial order value in USD
      "current_quantity": 104.00705,             // Current remaining quantity
      "current_usd_value": 2080141,              // Current remaining value in USD
      "current_time": 1745287267958,             // Current update time (timestamp)
      "executed_volume": 0,                      // Executed volume
      "executed_usd_value": 0,                   // Executed value in USD
      "trade_count": 0,                          // Number of executed trades
      "order_side": 2,                           // Order side: 1 = Buy, 2 = Sell
      "order_state": 1                           // Order state: 1 = Active, 2 = Completed
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/orderbook/large-limit-order": {
      "get": {
        "description": "",
        "operationId": "get_apispotorderbooklarge-limit-order",
        "responses": {
          "200": {
            "description": "",
            "content": {
              "application/json": {
                "examples": {
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"id\": 2536823422,\n      \"exchange_name\": \"Binance\",                // Exchange name\n      \"symbol\": \"BTCUSDT\",                       // Trading pair\n      \"base_asset\": \"BTC\",                       // Base asset\n      \"quote_asset\": \"USDT\",                     // Quote asset\n      \"price\": 20000,                            // Order price\n      \"start_time\": 1742615617000,               // Order start time (timestamp)\n      \"start_quantity\": 109.42454,               // Initial quantity\n      \"start_usd_value\": 2188490.8,              // Initial order value in USD\n      \"current_quantity\": 104.00705,             // Current remaining quantity\n      \"current_usd_value\": 2080141,              // Current remaining value in USD\n      \"current_time\": 1745287267958,             // Current update time (timestamp)\n      \"executed_volume\": 0,                      // Executed volume\n      \"executed_usd_value\": 0,                   // Executed value in USD\n      \"trade_count\": 0,                          // Number of executed trades\n      \"order_side\": 2,                           // Order side: 1 = Buy, 2 = Sell\n      \"order_state\": 1                           // Order state: 1 = Active, 2 = Completed\n    }\n  ]\n}\n"
                  }
                }
              }
            }
          }
        },
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Large Orderbook History

This endpoint provides completed historical large limit orders from the order book for futures trading.(thresholds: BTC ≥ 350K, ETH ≥ 250K, Other ≥ 10K)

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "id": 2895605135,
      "exchange_name": "Binance",               // Exchange name
      "symbol": "BTCUSDT",                      // Trading pair
      "base_asset": "BTC",                      // Base asset
      "quote_asset": "USDT",                    // Quote asset
      "price": 89205.9,                         // Order price
      "start_time": 1745287309000,              // Order start time (milliseconds)
      "start_quantity": 25.779,                 // Initial order quantity
      "start_usd_value": 2299638.8961,          // Initial order value (USD)
      "current_quantity": 25.779,               // Remaining quantity
      "current_usd_value": 2299638.8961,        // Remaining value (USD)
      "current_time": 1745287309000,            // Current timestamp (milliseconds)
      "executed_volume": 0,                     // Executed volume
      "executed_usd_value": 0,                  // Executed value (USD)
      "trade_count": 0,                         // Number of trades executed
      "order_side": 1,                          // Order side: 1 = Sell, 2 = Buy
      "order_state": 2,                         // Order state: 0 = Not started, 1 = Open, 2 = Filled, 3 = Cancelled
      "order_end_time": 1745287328000           // Order end time (milliseconds)
    }
    ....
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/orderbook/large-limit-order-history": {
      "get": {
        "description": "",
        "operationId": "get_endpoint",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Check supported pairs through the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": true,
            "description": "Start timestamp in milliseconds (e.g., 1723625037000).",
            "schema": {
              "type": "string",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": true,
            "description": "End timestamp in milliseconds (e.g., 1723626037000).",
            "schema": {
              "type": "string",
              "default": ""
            }
          },
          {
            "name": "state",
            "in": "query",
            "required": true,
            "description": "Status of the order — 1for ''In Progress'' 2 for \"Finish\" 3 for \"Revoke\"",
            "schema": {
              "type": "string",
              "default": "1"
            }
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair Taker Buy/Sell History

This endpoint provides historical data for the long/short ratio of taker buy and sell volumes in spot markets.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup | Standard | Professional | Enterprise |
| :------------- | :------- | :------ | :------- | :----------- | :--------- |
| Available      | ✅        | ✅       | ✅        | ✅            | ✅          |
| interval Limit | `>=4h`   | `>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1741622400000, // Timestamp in milliseconds
      "taker_buy_volume_usd": "10551.033", // Taker buy volume (USD)
      "taker_sell_volume_usd": "11308" // Taker sell volume (USD)
    },
    {
      "time": 1741626000000,
      "taker_buy_volume_usd": "15484.245",
      "taker_sell_volume_usd": "16316.118"
    },
    {
      "time": 1741629600000,
      "taker_buy_volume_usd": "20340.501",
      "taker_sell_volume_usd": "18977.660"
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/taker-buy-sell-volume/history": {
      "get": {
        "summary": "Taker Buy/Sell History",
        "description": "This API retrieves historical data for the long/short ratio of taker buy/sell volumes.",
        "operationId": "spot-taker-buysell-ratio-history",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741622400000, // Timestamp in milliseconds\n      \"taker_buy_volume_usd\": \"10551.033\", // Taker buy volume (USD)\n      \"taker_sell_volume_usd\": \"11308\" // Taker sell volume (USD)\n    },\n    {\n      \"time\": 1741626000000,\n      \"taker_buy_volume_usd\": \"15484.245\",\n      \"taker_sell_volume_usd\": \"16316.118\"\n    },\n    {\n      \"time\": 1741629600000,\n      \"taker_buy_volume_usd\": \"20340.501\",\n      \"taker_sell_volume_usd\": \"18977.660\"\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin Taker Buy/Sell History

This endpoint provides historical data for the long/short ratio of aggregated taker buy and sell volumes for spot cryptocurrencies.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup | Standard | Professional | Enterprise |
| :------------- | :------- | :------ | :------- | :----------- | :--------- |
| Available      | ✅        | ✅       | ✅        | ✅            | ✅          |
| interval Limit | `>=4h`   | `>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1741622400000, // Timestamp in milliseconds
      "aggregated_buy_volume_usd": 968834542.3787, // Aggregated buy volume (USD)
      "aggregated_sell_volume_usd": 1054582654.8138 // Aggregated sell volume (USD)
    },
    {
      "time": 1741626000000,
      "aggregated_buy_volume_usd": 1430620763.2041,
      "aggregated_sell_volume_usd": 1559166911.2821
    },
    {
      "time": 1741629600000,
      "aggregated_buy_volume_usd": 1897261721.0129,
      "aggregated_sell_volume_usd": 2003812276.7812
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/aggregated-taker-buy-sell-volume/history": {
      "get": {
        "summary": "Aggregated Taker Buy/Sell History",
        "description": "This API retrieves historical data for the long/short ratio of aggregated taker buy/sell volumes.",
        "operationId": "spot-aggregated-taker-buysell-history",
        "parameters": [
          {
            "name": "exchange_list",
            "in": "query",
            "required": true,
            "description": "exchange_list: List of exchange names to retrieve data from (e.g., 'Binance, OKX, Bybit')",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request.  Default: 1000, Maximum: 1000",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "unit",
            "in": "query",
            "required": false,
            "description": "Unit for the returned data, choose between 'usd' or 'coin'.",
            "schema": {
              "type": "string",
              "default": "usd"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741622400000, // Timestamp in milliseconds\n      \"aggregated_buy_volume_usd\": 968834542.3787, // Aggregated buy volume (USD)\n      \"aggregated_sell_volume_usd\": 1054582654.8138 // Aggregated sell volume (USD)\n    },\n    {\n      \"time\": 1741626000000,\n      \"aggregated_buy_volume_usd\": 1430620763.2041,\n      \"aggregated_sell_volume_usd\": 1559166911.2821\n    },\n    {\n      \"time\": 1741629600000,\n      \"aggregated_buy_volume_usd\": 1897261721.0129,\n      \"aggregated_sell_volume_usd\": 2003812276.7812\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Footprint History (90d)

This endpoint provides historical footprint chart data for spot markets, including buy and sell volumes at each price level.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ❌        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",  // code (0 = success)
  "data": [
    [
      1757808000,  // Timestamp (seconds)
      [
        [
          115765,        // Price start
          115770,        // Price end
          3.223,         // Taker buy volume 
          9.906,         // Taker sell volume 
          373118.1958,   // Taker buy volume (quote currency)
          1146773.5391,  // Taker sell volume (quote currency)
          373118.1958,   // Taker buy volume (USDT)
          1146773.5391,  // Taker sell volume (USDT)
          193,           // Taker buy trade count
          153            // Taker sell trade count
        ],
        [
          115770,
          115775,
          3.315,         // Taker buy volume
          0.528,         // Taker sell volume
          383782.5569,   // Taker buy volume (quote currency)
          61127.0686,    // Taker sell volume (quote currency)
          383782.5569,   // Taker buy volume (USDT)
          61127.0686,    // Taker sell volume (USDT)
          40,            // Taker buy trade count
          64             // Taker sell trade count
        ]
      ]
    ]
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/volume/footprint-history": {
      "get": {
        "description": "",
        "operationId": "get_new-endpoint-1",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Spot exchange names (Supported Binance, OKX,Bybit,Hyperliquid)",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer",
              "format": "int32"
            },
            "description": "Number of results per request. Default: 1000, Maximum: 1000"
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "default": "",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Cumulative Volume Delta (CVD)

This endpoint provides historical Cumulative Volume Delta (CVD) data for a single spot exchange trading pair, including taker buy and sell volumes over time.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "time": 1762254000000,
      "taker_buy_vol": 350281007.0211,
      "taker_sell_vol": 325339470.9493,
      "cum_vol_delta": 24941536.0718
    },
    {
      "time": 1762257600,
      "taker_buy_vol": 286399814.1275,
      "taker_sell_vol": 347409544.4937,
      "cum_vol_delta": -36068194.2944
    },
    {
      "time": 1762261200,
      "taker_buy_vol": 299952362.4807,
      "taker_sell_vol": 323978642.5934,
      "cum_vol_delta": -60094474.4071
    },
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/cvd/history": {
      "get": {
        "description": "",
        "operationId": "get_apispotcvdhistory",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API."
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "required": true,
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w"
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per request. Default: 1000, Maximum: 1000"
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).  The starting timestamp from which CVD calculation begins."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "unit",
            "schema": {
              "type": "string"
            },
            "description": "Unit for the returned data, choose between 'usd' or 'coin'.   Default: 'usd'"
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Aggregated Cumulative Volume Delta (CVD)

This endpoint provides historical CVD data for a single cryptocurrency within one spot exchange, aggregated across multiple trading pairs.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "time": 1762254000000,
      "agg_taker_buy_vol": 461937243.0899,
      "agg_taker_sell_vol": 415687343.2719,
      "cum_vol_delta": 46249899.818
    },
    {
      "time": 1762257600,
      "agg_taker_buy_vol": 390296231.4588,
      "agg_taker_sell_vol": 469137635.9107,
      "cum_vol_delta": -32591504.6339
    },
    {
      "time": 1762261200,
      "agg_taker_buy_vol": 461378798.1884,
      "agg_taker_sell_vol": 450407935.7885,
      "cum_vol_delta": -21620642.234
    },
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/aggregated-cvd/history": {
      "get": {
        "description": "",
        "operationId": "get_apispotaggregated-cvdhistory",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange_list",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Comma-separated exchange names (e.g., \"binance, okx, bybit\"). Retrieve supported exchanges via the 'supported-exchange-pairs' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTC"
            },
            "description": "Trading pair (e.g., BTC). Retrieve supported coins via the 'support-coins' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "required": true,
            "description": "Time interval for data aggregation.\nSupported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w\n"
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per request. Default: 1000, Maximum: 4500"
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).  The starting timestamp from which CVD calculation begins."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "\nEnd timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "unit",
            "schema": {
              "type": "string"
            },
            "description": "Unit for the returned data, choose between 'usd' or 'coin'.  Default: 'usd'"
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin NetFlow

This endpoint provides coin net flow data for spot.

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "symbol": "BTC",
      "taker_buy_volume_usd_5m": 23817063.00355,
      "taker_sell_volume_usd_5m": 14688850.4490948,
      "net_flow_usd_5m": 9128212.5544552,
      "taker_buy_volume_usd_15m": 64458138.15245,
      "taker_sell_volume_usd_15m": 56267852.8582948,
      "net_flow_usd_15m": 8190285.2941552,
      "taker_buy_volume_usd_30m": 152744538.92745,
      "taker_sell_volume_usd_30m": 122661161.6758948,
      "net_flow_usd_30m": 30083377.2515552,
      "taker_buy_volume_usd_1h": 440544708.75065,
      "taker_sell_volume_usd_1h": 326579508.8264948,
      "net_flow_usd_1h": 113965199.9241552,
      "taker_buy_volume_usd_2h": 762982613.25415,
      "taker_sell_volume_usd_2h": 579323636.6009948,
      "net_flow_usd_2h": 183658976.6531552,
      "taker_buy_volume_usd_4h": 2083240736.38015,
      "taker_sell_volume_usd_4h": 1464050013.7042947,
      "net_flow_usd_4h": 619190722.6758552,
      "taker_buy_volume_usd_6h": 2811782257.79735,
      "taker_sell_volume_usd_6h": 2115918461.0476947,
      "net_flow_usd_6h": 695863796.7496552,
      "taker_buy_volume_usd_8h": 5569645388.97045,
      "taker_sell_volume_usd_8h": 4908424264.731495,
      "net_flow_usd_8h": 661221124.2389553,
      "taker_buy_volume_usd_12h": 9808385961.73665,
      "taker_sell_volume_usd_12h": 9239720429.892195,
      "net_flow_usd_12h": 568665531.8444552,
      "taker_buy_volume_usd_24h": 15783807234.40935,
      "taker_sell_volume_usd_24h": 15888011086.572395,
      "net_flow_usd_24h": -104203852.1630448,
      "taker_buy_volume_usd_7d": 98531427734.15463,
      "taker_sell_volume_usd_7d": 97358408204.01096,
      "net_flow_usd_1w": 1173019530.1436665,
      "taker_buy_volume_usd_15d": 173153061928.49524,
      "taker_sell_volume_usd_15d": 172364751943.40836,
      "net_flow_usd_15d": 788309985.0868665,
      "taker_buy_volume_usd_30d": 423872219745.3059,
      "taker_sell_volume_usd_30d": 427388634817.09235,
      "net_flow_usd_30d": -3516415071.7864337,
      "market_cap": 1823476500360.4873
    },
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/spot/netflow-list": {
      "get": {
        "description": "",
        "operationId": "get_apispotnetflow-list",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "per_page",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per page."
          },
          {
            "in": "query",
            "name": "page",
            "schema": {
              "type": "integer"
            },
            "description": "Page number for pagination, default: 1.\n\n"
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Option Max Pain

This endpoint provides the max pain price for options.

***Cache / Update Frequency:*** every 1 minute for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

&#x20;

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "date": "250422",                                   // Date (YYMMDD format)
      "call_open_interest_market_value": 1616749.22,      // Call option market value (USD)
      "put_open_interest": 512.5,                         // Put option open interest (contracts)
      "put_open_interest_market_value": 49687.62,         // Put option market value (USD)
      "max_pain_price": "84000",                          // Max pain price
      "call_open_interest": 953.7,                        // Call option open interest (contracts)
      "call_open_interest_notional": 83519113.56,         // Call option notional value (USD)
      "put_open_interest_notional": 44881569.13           // Put option notional value (USD)
    },
    {
      "date": "250423",                                   // Date (YYMMDD format)
      "call_open_interest_market_value": 2274700.52,      // Call option market value (USD)
      "put_open_interest": 1204.3,                        // Put option open interest (contracts)
      "put_open_interest_market_value": 374536.01,        // Put option market value (USD)
      "max_pain_price": "85000",                          // Max pain price
      "call_open_interest": 1302.2,                       // Call option open interest (contracts)
      "call_open_interest_notional": 114040373.53,        // Call option notional value (USD)
      "put_open_interest_notional": 105465691.73          // Put option notional value (USD)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/option/max-pain": {
      "get": {
        "summary": "Option Max Pain",
        "description": "",
        "operationId": "option-max-pain",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC,ETH). ",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Deribit, Binance, OKX). ",
            "schema": {
              "type": "string",
              "default": "Deribit"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"date\": \"250422\",                                   // Date (YYMMDD format)\n      \"call_open_interest_market_value\": 1616749.22,      // Call option market value (USD)\n      \"put_open_interest\": 512.5,                         // Put option open interest (contracts)\n      \"put_open_interest_market_value\": 49687.62,         // Put option market value (USD)\n      \"max_pain_price\": \"84000\",                          // Max pain price\n      \"call_open_interest\": 953.7,                        // Call option open interest (contracts)\n      \"call_open_interest_notional\": 83519113.56,         // Call option notional value (USD)\n      \"put_open_interest_notional\": 44881569.13           // Put option notional value (USD)\n    },\n    {\n      \"date\": \"250423\",                                   // Date (YYMMDD format)\n      \"call_open_interest_market_value\": 2274700.52,      // Call option market value (USD)\n      \"put_open_interest\": 1204.3,                        // Put option open interest (contracts)\n      \"put_open_interest_market_value\": 374536.01,        // Put option market value (USD)\n      \"max_pain_price\": \"85000\",                          // Max pain price\n      \"call_open_interest\": 1302.2,                       // Call option open interest (contracts)\n      \"call_open_interest_notional\": 114040373.53,        // Call option notional value (USD)\n      \"put_open_interest_notional\": 105465691.73          // Put option notional value (USD)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Options Info

This endpoint provides detailed information about open interest and trading volume for options across different exchanges

***Cache / Update Frequency:*** every 30 seconds for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "exchange_name": "All",                           // Exchange name
      "open_interest": 361038.78,                       // Open interest (contracts)
      "oi_market_share": 100,                           // Market share (%)
      "open_interest_change_24h": 2.72,                 // 24h open interest change (%)
      "open_interest_usd": 31623069708.138245,          // Open interest value (USD)
      "volume_usd_24h": 2764676957.0569425,             // 24h trading volume (USD)
      "volume_change_percent_24h": 303.1                // 24h volume change (%)
    },
    {
      "exchange_name": "Deribit",                       // Exchange name
      "open_interest": 262641.9,                        // Open interest (contracts)
      "oi_market_share": 72.74,                         // Market share (%)
      "open_interest_change_24h": 2.57,                 // 24h open interest change (%)
      "open_interest_usd": 23005403973.349,             // Open interest value (USD)
      "volume_usd_24h": 2080336672.709                  // 24h trading volume (USD)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/option/info": {
      "get": {
        "summary": "Info",
        "description": "",
        "operationId": "info",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC,ETH). ",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"exchange_name\": \"All\",                           // Exchange name\n      \"open_interest\": 361038.78,                       // Open interest (contracts)\n      \"oi_market_share\": 100,                           // Market share (%)\n      \"open_interest_change_24h\": 2.72,                 // 24h open interest change (%)\n      \"open_interest_usd\": 31623069708.138245,          // Open interest value (USD)\n      \"volume_usd_24h\": 2764676957.0569425,             // 24h trading volume (USD)\n      \"volume_change_percent_24h\": 303.1                // 24h volume change (%)\n    },\n    {\n      \"exchange_name\": \"Deribit\",                       // Exchange name\n      \"open_interest\": 262641.9,                        // Open interest (contracts)\n      \"oi_market_share\": 72.74,                         // Market share (%)\n      \"open_interest_change_24h\": 2.57,                 // 24h open interest change (%)\n      \"open_interest_usd\": 23005403973.349,             // Open interest value (USD)\n      \"volume_usd_24h\": 2080336672.709                  // 24h trading volume (USD)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange Open Interest History

This endpoint provides historical open interest data for options across different exchanges

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                                 
  "msg": "success",                            
  "data": [
    {
      "time_list": [1691460000000, ...],       // Array of timestamps (in milliseconds)
      "price_list": [29140.9, ...],            // Array of prices corresponding to each timestamp
      "data_map": {                            // Open Interest (OI) data by exchange
        "huobi": [15167.03527, ...],           // OI data from Huobi exchange
        "gate": [23412.723, ...],              // OI data from Gate exchange
        ...
      }
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/option/exchange-oi-history": {
      "get": {
        "summary": "Exchange Open Interest History",
        "description": "",
        "operationId": "exchange-open-interest-history",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC,ETH). ",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "unit",
            "in": "query",
            "required": true,
            "description": "Specify the unit for the returned data. Supported values depend on the symbol. If symbol is BTC, choose between USD or BTC. For ETH, choose between USD or ETH.",
            "schema": {
              "type": "string",
              "default": "USD"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for the data. Supported values: 1h, 4h, 12h, all.",
            "schema": {
              "type": "string",
              "default": "1h"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                                 \n  \"msg\": \"success\",                            \n  \"data\": [\n    {\n      \"time_list\": [1691460000000, ...],       // Array of timestamps (in milliseconds)\n      \"price_list\": [29140.9, ...],            // Array of prices corresponding to each timestamp\n      \"data_map\": {                            // Open Interest (OI) data by exchange\n        \"huobi\": [15167.03527, ...],           // OI data from Huobi exchange\n        \"gate\": [23412.723, ...],              // OI data from Gate exchange\n        ...\n      }\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange Volume History

This endpoint provides historical trading volume data for options across different exchanges

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                                
  "msg": "success",                            
  "data": [
    {
      "time_list": [1691460000000, ...],       // Array of timestamps (in milliseconds)
      "price_list": [29140.9, ...],            // Array of prices corresponding to each timestamp
      "data_map": {                            // Volume data by exchange
        "huobi": [15167.03527, ...],           // Volume data from Huobi exchange
        "gate": [23412.723, ...],              // Volume data from Gate exchange
        ...
      }
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/option/exchange-vol-history": {
      "get": {
        "summary": "Exchange Volume History",
        "description": "",
        "operationId": "exchange-volume-history",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC,ETH). ",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "unit",
            "in": "query",
            "required": true,
            "description": "Specify the unit for the returned data. Supported values depend on the symbol. If symbol is BTC, choose between USD or BTC. For ETH, choose between USD or ETH.",
            "schema": {
              "type": "string",
              "default": "USD"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                                \n  \"msg\": \"success\",                            \n  \"data\": [\n    {\n      \"time_list\": [1691460000000, ...],       // Array of timestamps (in milliseconds)\n      \"price_list\": [29140.9, ...],            // Array of prices corresponding to each timestamp\n      \"data_map\": {                            // Volume data by exchange\n        \"huobi\": [15167.03527, ...],           // Volume data from Huobi exchange\n        \"gate\": [23412.723, ...],              // Volume data from Gate exchange\n        ...\n      }\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange Assets

This endpoint provides asset holdings data for exchange wallets, including wallet address, asset balance, USD value, and real-time price information for each asset.

***Cache / Update Frequency:*** every 1 hour for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Respones Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "wallet_address": "34xp4vRoCGJym3xR7yCVPFHoCNxv4Twseo",
      "balance": 248597.54,
      "balance_usd": 21757721869.92,
      "symbol": "BTC",
      "assets_name": "Bitcoin",
      "price": 87521.87117346626
    },
    {
      "wallet_address": "3M219KR5vEneNb47ewrPfWyb5jQ2DjxRP6",
      "balance": 139456.08,
      "balance_usd": 12205457068.12,
      "symbol": "BTC",
      "assets_name": "Bitcoin",
      "price": 87521.87117346626
    },
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/exchange/assets": {
      "get": {
        "description": "",
        "operationId": "get_apiexchangeassets",
        "responses": {
          "200": {
            "description": "",
            "content": {
              "application/json": {
                "examples": {
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"wallet_address\": \"34xp4vRoCGJym3xR7yCVPFHoCNxv4Twseo\",\n      \"balance\": 248597.54,\n      \"balance_usd\": 21757721869.92,\n      \"symbol\": \"BTC\",\n      \"assets_name\": \"Bitcoin\",\n      \"price\": 87521.87117346626\n    },\n    {\n      \"wallet_address\": \"3M219KR5vEneNb47ewrPfWyb5jQ2DjxRP6\",\n      \"balance\": 139456.08,\n      \"balance_usd\": 12205457068.12,\n      \"symbol\": \"BTC\",\n      \"assets_name\": \"Bitcoin\",\n      \"price\": 87521.87117346626\n    },"
                  }
                }
              }
            }
          }
        },
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name (e.g., Binance). Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "per_page",
            "in": "query",
            "required": false,
            "description": "Number of results per page.",
            "schema": {
              "type": "string",
              "default": "10"
            }
          },
          {
            "name": "page",
            "in": "query",
            "required": false,
            "description": "Page number for pagination, default: 1",
            "schema": {
              "type": "string",
              "default": "1"
            }
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange Balance List

This endpoint provides exchange-level asset balance data, including total holdings and percentage changes over 1-day, 7-day, and 30-day periods.

***Cache / Update Frequency:*** every 1 hour for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                                  
  "msg": "success",                            
  "data": [
    {
      "exchange_name": "Coinbase",               // Exchange name
      "total_balance": 716590.351233,            // Total balance
      "balance_change_1d": 638.797302,           // Balance change in 24 hours
      "balance_change_percent_1d": 0.09,         // Balance change percentage in 24 hours (%)
      "balance_change_7d": 799.967408,           // Balance change in 7 days
      "balance_change_percent_7d": 0.11,         // Balance change percentage in 7 days (%)
      "balance_change_30d": -29121.977486,       // Balance change in 30 days
      "balance_change_percent_30d": -3.91        // Balance change percentage in 30 days (%)
    },
    {
      "exchange_name": "Binance",                // Exchange name
      "total_balance": 582344.497738,            // Total balance
      "balance_change_1d": 505.682778,           // Balance change in 24 hours
      "balance_change_percent_1d": 0.09,         // Balance change percentage in 24 hours (%)
      "balance_change_7d": -3784.88544,          // Balance change in 7 days
      "balance_change_percent_7d": -0.65,        // Balance change percentage in 7 days (%)
      "balance_change_30d": 3753.870055,         // Balance change in 30 days
      "balance_change_percent_30d": 0.65         // Balance change percentage in 30 days (%)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/exchange/balance/list": {
      "get": {
        "summary": "Exchange Balance List",
        "description": "",
        "operationId": "exchange-balance-list",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin eg. BTC , ETH , USDT(ETH)",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange Balance Chart

This endpoint provides historical chart data of exchange asset balances over time, along with corresponding price data.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                                 
  "msg": "success",                            
  "data": [
    {
      "time_list": [1691460000000, ...],       // Array of timestamps (in milliseconds)
      "price_list": [29140.9, ...],            // Array of prices corresponding to each timestamp
      "data_map": {                            // Balance data by exchange
        "huobi": [15167.03527, ...],           // Balance data from Huobi exchange
        "gate": [23412.723, ...],              // Balance data from Gate exchange
        ...
      }
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/exchange/balance/chart": {
      "get": {
        "summary": "Exchange Balance Chart",
        "description": "",
        "operationId": "exchange-balance-chart",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin eg. BTC, ETH",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                                 \n  \"msg\": \"success\",                            \n  \"data\": [\n    {\n      \"time_list\": [1691460000000, ...],       // Array of timestamps (in milliseconds)\n      \"price_list\": [29140.9, ...],            // Array of prices corresponding to each timestamp\n      \"data_map\": {                            // Balance data by exchange\n        \"huobi\": [15167.03527, ...],           // Balance data from Huobi exchange\n        \"gate\": [23412.723, ...],              // Balance data from Gate exchange\n        ...\n      }\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchange On-chain Transfers (ERC-20)

This endpoint provides on-chain transfer records (ERC-20) for exchanges.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "transaction_hash": "0xb8d08182d2de176ac42dceba9ff82a7a5fe650c1e56285d6810daac9561ff9dc", // Transaction hash
      "asset_symbol": "USDT",                       // Asset symbol
      "amount_usd": 9998.5,                         // Amount in USD
      "asset_quantity": 9998.5,                     // Quantity
      "exchange_name": "Coinbase",                 // Exchange name
      "transfer_type": 1,                           // Transfer type: 1 = Inflow, 2 = Outflow, 3 = Internal transfer
      "from_address": "0x16c6897438c4f0c7894862d884549e8564c4025f", // From address
      "to_address": "0xa9d1e08c7793af67e9d92fe308d5697fb81d3e43",   // To address
      "transaction_time": 1745224211                // Transaction time (timestamp in seconds)
    },
    {
      "transaction_hash": "0x033c56cb05654f2c360235eff99c84f0eee9c6330fc7012930adfe0a88789c0f", // Transaction hash
      "asset_symbol": "MANA",                       // Asset symbol
      "amount_usd": 6368.95196834,                  // Amount in USD
      "asset_quantity": 20091.33113044,             // Quantity
      "exchange_name": "Binance",                  // Exchange name
      "transfer_type": 1,                           // Transfer type: 1 = Inflow, 2 = Outflow, 3 = Internal transfer
      "from_address": "0x06fd4ba7973a0d39a91734bbc35bc2bcaa99e3b0", // From address
      "to_address": "0x28c6c06298d514db089934071355e5743bf21d60",   // To address
      "transaction_time": 1745224211                // Transaction time (timestamp in seconds)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/exchange/chain/tx/list": {
      "get": {
        "summary": "Exchange On-chain Transfers (ERC-20)",
        "description": "The API retrieves on-chain transfer records for exchanges.",
        "operationId": "exchange-onchain-transfers",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": false,
            "description": "Must be a token symbol supported by the ERC-20 protocol on the Ethereum (ETH) network.",
            "schema": {
              "type": "string",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1706089927315).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": 1706089927315
            }
          },
          {
            "name": "min_usd",
            "in": "query",
            "required": false,
            "description": "Minimum transfer amount filter, specified in USD.",
            "schema": {
              "type": "number",
              "format": "double",
              "default": ""
            }
          },
          {
            "name": "per_page",
            "in": "query",
            "required": false,
            "description": "Number of results per page.  Max:100",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "10"
            }
          },
          {
            "name": "page",
            "in": "query",
            "required": false,
            "description": "Page number for pagination, default: 1.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": "1"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"transaction_hash\": \"0xb8d08182d2de176ac42dceba9ff82a7a5fe650c1e56285d6810daac9561ff9dc\", // Transaction hash\n      \"asset_symbol\": \"USDT\",                       // Asset symbol\n      \"amount_usd\": 9998.5,                         // Amount in USD\n      \"asset_quantity\": 9998.5,                     // Quantity\n      \"exchange_name\": \"Coinbase\",                 // Exchange name\n      \"transfer_type\": 1,                           // Transfer type: 1 = Inflow, 2 = Outflow, 3 = Internal transfer\n      \"from_address\": \"0x16c6897438c4f0c7894862d884549e8564c4025f\", // From address\n      \"to_address\": \"0xa9d1e08c7793af67e9d92fe308d5697fb81d3e43\",   // To address\n      \"transaction_time\": 1745224211                // Transaction time (timestamp in seconds)\n    },\n    {\n      \"transaction_hash\": \"0x033c56cb05654f2c360235eff99c84f0eee9c6330fc7012930adfe0a88789c0f\", // Transaction hash\n      \"asset_symbol\": \"MANA\",                       // Asset symbol\n      \"amount_usd\": 6368.95196834,                  // Amount in USD\n      \"asset_quantity\": 20091.33113044,             // Quantity\n      \"exchange_name\": \"Binance\",                  // Exchange name\n      \"transfer_type\": 1,                           // Transfer type: 1 = Inflow, 2 = Outflow, 3 = Internal transfer\n      \"from_address\": \"0x06fd4ba7973a0d39a91734bbc35bc2bcaa99e3b0\", // From address\n      \"to_address\": \"0x28c6c06298d514db089934071355e5743bf21d60\",   // To address\n      \"transaction_time\": 1745224211                // Transaction time (timestamp in seconds)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Whale Transfer

This endpoint provides large on-chain transfers (minimum $10M) within the past six months across major blockchains, including Bitcoin, Ethereum, Tron, Ripple, Dogecoin, Litecoin, Polygon, Algorand, Bitcoin Cash, and Solana.

Cache / Update Frequency: Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0", // status: "0" = success
  "data": [
    {
      "transaction_hash": "0x910ade7323eae57017c1894078ff1ce319fe908709ba185d81147588ceb06dcc",//transaction hash
      "amount_usd": "18403606.873493258", // transfer value in USD
      "asset_quantity": "10081.791421235566", // transferred amount
      "asset_symbol": "WETH", // asset symbol
      "from": "unknown wallet", // sender 
      "to": "unknown wallet", // receiver 
      "blockchain_name": "ethereum", // blockchain name
      "block_height": 22402402, // block number
      "block_timestamp": 1746265043 // block time (unix)
    },
    {
      "transaction_hash": "7b1fa0327a1e68fbcc397eee0a75ae8ced8c19c08d32f5cfd2ec5d3ba04e59fe",//transaction hash
      "amount_usd": "18413630.94247512", // transfer value in USD
      "asset_quantity": "10087.28276721801", // transferred amount
      "asset_symbol": "WETH", // asset symbol
      "from": "unknown wallet", // sender 
      "to": "unknown wallet", // receiver 
      "blockchain_name": "ethereum", // blockchain name
      "block_height": 22402402, // block number
      "block_timestamp": 1746265043 // block time (unix)
    }
    ....
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/chain/v2/whale-transfer": {
      "get": {
        "description": "",
        "operationId": "get_apichainwhale-transfer",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string"
            },
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API."
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "string"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "string"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Token Unlock List

This endpoint returns token unlock data and upcoming unlock schedules.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

```json
{
  "code": "0", // response code
  "data": [ // token list
    {
      "symbol": "GT", // token symbol
      "name": "GateToken", // token name
      "symbol_logo_url": "https://cdn.coinglasscdn.com/static/img/coins/gt.jpg", // logo url
      "price": 10.377, // last price
      "price_change_percent_24h": 2.67, // 24h change %
      "market_cap": 1217683606.698, // market cap
      "total_supply": 300000000, // total supply
      "fully_diluted_valuation": 3115642754.097, // FDV
      "total_locked": 74868300, // locked tokens
      "circulating_supply": 117344474, // circulating supply
      "total_unlocked": 162691500, // unlocked tokens
      "next_unlock_date": 1765152000000, // next unlock time
      "next_unlock_tokens": 48600, // next unlock amount
      "next_unlock_of_circulating": 0.041416522093745974, // % of circulating
      "next_unlock_of_supply": 0.0162 // % of total supply
    },
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/coin/unlock-list": {
      "get": {
        "description": "",
        "operationId": "get_apicoinunlock-list",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "per_page",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per page."
          },
          {
            "in": "query",
            "name": "page",
            "schema": {
              "type": "integer"
            },
            "description": "Page number for pagination, default: 1."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Token Vesting

This endpoint returns detailed vesting data and upcoming unlock schedules for a specific token.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

<br />

```json
{
  "code": "0",
  "data": {
 {
  "market_cap": 9366969675.066894, // market cap
  "symbol": "HYPE", // token symbol
  "total_untracked": 451880000, // untracked supply
  "listing_date": 1732838400000, // listing time
  "vesting_start_date": 1732838400000, // vesting start
  "total_supply": 999835210, // total supply
  "total_locked": 236721940, // total locked
  "total_unlocked": 310986320, // total unlocked
  "vesting_end_date": 1859068800000, // vesting end
  "next_unlock": { // next unlock info
    "date": 1764720000000, // unlock time
    "next_unlock_token_amount": "216580" // unlock amount
  },
  "circulating_supply": 270772999, // circulating supply
  "total_untracked_percent": 45.188, // untracked percent
  "allocations": [ // allocation list
    {
      "is_untracked": true, // untracked flag
      "allocation_of_supply": 38.888, // supply percent
      "name": "Future Emissions & Community Rewards", // allocation name
      "token_amount": "388880000" // token amount
    },
    {
      "is_untracked": false, // untracked flag
      "allocation_of_supply": 31, // supply percent
      "name": "Genesis Distribution", // allocation name
      "unlock_type": "nonlinear", // unlock type
      "token_amount": "310000000", // token amount
      "tge_unlocked_token_amount": "310000000", // TGE unlocked
      "unlocked_token_amount": "310000000", // total unlocked
      "tge_unlock_percent": 100 // TGE percent
    },
    {
      "is_untracked": false, // untracked flag
      "vesting_start_date": 1764374400000, // vesting start
      "locked_token_amount": "236721940", // locked amount
      "vesting_end_date": 1859068800000, // vesting end
      "tge_unlocked_token_amount": "0", // TGE unlocked
      "next_unlock": { // next unlock info
        "date": 1764720000000, // unlock time
        "next_unlock_token_amount": "216580" // unlock amount
      },
      "unlocked_token_amount": "866320", // unlocked amount
      "tge_unlock_percent": 0, // TGE percent
      "vesting_duration_value": 3, // duration value
      "vesting_duration_type": "year", // duration type
      "allocation_of_supply": 23.8, // supply percent
      "unlock_frequency_type": "day", // unlock unit
      "name": "Core Contributors", // allocation name
      "unlock_type": "linear", // unlock type
      "token_amount": "238000000", // token amount
      "unlock_frequency_value": 1 // unlock interval
    },
    {
      "is_untracked": true, // untracked flag
      "allocation_of_supply": 6, // supply percent
      "name": "Hyper Foundation", // allocation name
      "token_amount": "60000000" // token amount
    },
    {
      "is_untracked": true, // untracked flag
      "allocation_of_supply": 0.3, // supply percent
      "name": "Community Grants", // allocation name
      "token_amount": "3000000" // token amount
    },
    {
      "is_untracked": false, // untracked flag
      "allocation_of_supply": 0.012, // supply percent
      "name": "HIP-2", // allocation name
      "unlock_type": "nonlinear", // unlock type
      "token_amount": "120000", // token amount
      "tge_unlocked_token_amount": "120000", // TGE unlocked
      "unlocked_token_amount": "120000", // total unlocked
      "tge_unlock_percent": 100 // TGE percent
    }
  ],
  "fully_diluted_valuation": 34587740013.671524, // FDV
  "name": "Hyperliquid", // project name
  "max_supply": 1000000000, // max supply
  "chart": [ // chart data
    {
      "date": 1732838400000, // chart time
      "allocations": [ // chart allocations
        {
          "name": "Genesis Distribution", // name
          "unlocked_percent": 31, // unlocked percent
          "token_amount": "310000000", // token amount
          "unlocked_token_amount": "310000000" // unlocked amount
        },
        {
          "name": "Core Contributors", // name
          "unlocked_percent": 0, // unlocked percent
          "token_amount": "238000000", // token amount
          "unlocked_token_amount": "0" // unlocked amount
        },
        {
          "name": "HIP-2", // name
          "unlocked_percent": 0.012, // unlocked percent
          "token_amount": "120000", // token amount
          "unlocked_token_amount": "120000" // unlocked amount
        }
      ],
      "is_tge": true, // is TGE flag
      "unlocked_percent": 31.012, // total percent
      "unlocked_token_amount": "310120000" // total unlocked
    }
    ],
    "untracked_allocation_names": [
      "Community Grants",
      "Future Emissions & Community Rewards",
      "Hyper Foundation"
    ]
  }
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/coin/vesting": {
      "get": {
        "description": "",
        "operationId": "get_apicoinvesting",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "HYPE"
            },
            "required": true,
            "description": "Trading coin (e.g., HYPE). Retrieve supported coins via the 'token-unlock-list' API."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin ETF List

This endpoint provides a list of key status information for Bitcoin Exchange-Traded Funds (ETFs).

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "ticker": "GBTC",                                // ETF identifier
      "fund_name": "Grayscale Bitcoin Trust ETF",      // Fund name
      "region": "us",                                  // Region
      "market_status": "early_trading",                // Market status (open/closed/early_trading, etc.)
      "primary_exchange": "ARCX",                      // Primary exchange
      "cik_code": "0001588489",                        // CIK code (unique identifier)
      "fund_type": "Spot",                             // Fund type (Spot/ETF/Futures, etc.)
      "list_date": 1424822400000,                      // Listing date (timestamp in milliseconds)
      "shares_outstanding": "240750100",               // Shares outstanding
      "aum_usd": "16137543152.34",                     // Assets under management (USD)
      "management_fee_percent": "1.5",                 // Management fee (%)
      "last_trade_time": 1745225312958,                // Last trade time (timestamp in milliseconds)
      "last_quote_time": 1745225389483,                // Last quote time (timestamp in milliseconds)
      "volume_quantity": 1068092,                      // Volume quantity
      "volume_usd": 71485902.2312,                     // Volume in USD
      "price_change_usd": 0.47,                        // Price change (USD)
      "price_change_percent": 0.71,                    // Price change (%)
      "asset_details": {
        "net_asset_value_usd": 67.03,                  // Net asset value (USD)
        "premium_discount_percent": 0.09,              // Premium/discount rate (%)
        "btc_holding": 190124.5441,                    // BTC balance
        "btc_change_percent_24h": 0,                   // 24h BTC change (%)
        "btc_change_24h": -7.8136,                     // 24h BTC change amount
        "btc_change_percent_7d": -0.32,                // 7d BTC change (%)
        "btc_change_7d": -615.563,                     // 7d BTC change amount
        "update_date": "2025-04-17"                    // Update date
      },
      "update_timestamp": 1745224505000                // Data update timestamp (milliseconds)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/bitcoin/list": {
      "get": {
        "summary": "Bitcoin ETF List",
        "description": "This API retrieves a list of key status information for Bitcoin Exchange-Traded Funds (ETFs).",
        "operationId": "bitcoin-etfs",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"ticker\": \"GBTC\",                                // ETF identifier\n      \"fund_name\": \"Grayscale Bitcoin Trust ETF\",      // Fund name\n      \"region\": \"us\",                                  // Region\n      \"market_status\": \"early_trading\",                // Market status (open/closed/early_trading, etc.)\n      \"primary_exchange\": \"ARCX\",                      // Primary exchange\n      \"cik_code\": \"0001588489\",                        // CIK code (unique identifier)\n      \"fund_type\": \"Spot\",                             // Fund type (Spot/ETF/Futures, etc.)\n      \"list_date\": 1424822400000,                      // Listing date (timestamp in milliseconds)\n      \"shares_outstanding\": \"240750100\",               // Shares outstanding\n      \"aum_usd\": \"16137543152.34\",                     // Assets under management (USD)\n      \"management_fee_percent\": \"1.5\",                 // Management fee (%)\n      \"last_trade_time\": 1745225312958,                // Last trade time (timestamp in milliseconds)\n      \"last_quote_time\": 1745225389483,                // Last quote time (timestamp in milliseconds)\n      \"volume_quantity\": 1068092,                      // Volume quantity\n      \"volume_usd\": 71485902.2312,                     // Volume in USD\n      \"price_change_usd\": 0.47,                        // Price change (USD)\n      \"price_change_percent\": 0.71,                    // Price change (%)\n      \"asset_details\": {\n        \"net_asset_value_usd\": 67.03,                  // Net asset value (USD)\n        \"premium_discount_percent\": 0.09,              // Premium/discount rate (%)\n        \"btc_holding\": 190124.5441,                    // BTC balance\n        \"btc_change_percent_24h\": 0,                   // 24h BTC change (%)\n        \"btc_change_24h\": -7.8136,                     // 24h BTC change amount\n        \"btc_change_percent_7d\": -0.32,                // 7d BTC change (%)\n        \"btc_change_7d\": -615.563,                     // 7d BTC change amount\n        \"update_date\": \"2025-04-17\"                    // Update date\n      },\n      \"update_timestamp\": 1745224505000                // Data update timestamp (milliseconds)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Hong Kong ETF Flows History

This endpoint provides historical data on ETF flow activity for Bitcoin ETFs in the Hong Kong market.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "timestamp": 1714435200000,                     // Date (timestamp in milliseconds)
      "flow_usd": 247866000,                          // Total capital inflow (USD)
      "price_usd": 63842.4,                           // BTC price on that date (USD)
      "etf_flows": [                                  // ETF capital flow details
        {
          "etf_ticker": "CHINAAMC",                   // ETF ticker
          "flow_usd": 123610690                       // Capital inflow for this ETF (USD)
        },
        {
          "etf_ticker": "HARVEST",                    // ETF ticker
          "flow_usd": 63138000                        // Capital inflow for this ETF (USD)
        },
        {
          "etf_ticker": "BOSERA&HASHKEY",             // ETF ticker
          "flow_usd": 61117310                        // Capital inflow for this ETF (USD)
        }
      ]
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/hk-etf/bitcoin/flow-history": {
      "get": {
        "summary": "Hong Kong ETF Flows History",
        "description": "This API retrieves a list of key status information regarding the history of ETF flows.",
        "operationId": "hong-kong-bitcoin-etf-flow-history",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"timestamp\": 1714435200000,                     // Date (timestamp in milliseconds)\n      \"flow_usd\": 247866000,                          // Total capital inflow (USD)\n      \"price_usd\": 63842.4,                           // BTC price on that date (USD)\n      \"etf_flows\": [                                  // ETF capital flow details\n        {\n          \"etf_ticker\": \"CHINAAMC\",                   // ETF ticker\n          \"flow_usd\": 123610690                       // Capital inflow for this ETF (USD)\n        },\n        {\n          \"etf_ticker\": \"HARVEST\",                    // ETF ticker\n          \"flow_usd\": 63138000                        // Capital inflow for this ETF (USD)\n        },\n        {\n          \"etf_ticker\": \"BOSERA&HASHKEY\",             // ETF ticker\n          \"flow_usd\": 61117310                        // Capital inflow for this ETF (USD)\n        }\n      ]\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF NetAssets History

This endpoint provides historical data on the net assets of Bitcoin Exchange-Traded Funds (ETFs).

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "net_assets_usd": 51671409241.39,         // Net asset value (USD)
      "change_usd": 655300000,                  // Daily capital change (USD)
      "timestamp": 1704931200000,               // Date (timestamp in milliseconds)
      "price_usd": 46337.8                      // BTC price on that date (USD)
    },
    {
      "net_assets_usd": 51874409241.39,         // Net asset value (USD)
      "change_usd": 203000000,                  // Daily capital change (USD)
      "timestamp": 1705017600000,               // Date (timestamp in milliseconds)
      "price_usd": 42788.9                      // BTC price on that date (USD)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/bitcoin/net-assets/history": {
      "get": {
        "summary": "ETF NetAssets History",
        "description": "This API retrieves the historical net assets data for ETFs (Exchange-Traded Funds)",
        "operationId": "bitcoin-etf-netassets-history",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "required": false,
            "description": "ETF ticker symbol (e.g., GBTC, IBIT).",
            "schema": {
              "type": "string",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"net_assets_usd\": 51671409241.39,         // Net asset value (USD)\n      \"change_usd\": 655300000,                  // Daily capital change (USD)\n      \"timestamp\": 1704931200000,               // Date (timestamp in milliseconds)\n      \"price_usd\": 46337.8                      // BTC price on that date (USD)\n    },\n    {\n      \"net_assets_usd\": 51874409241.39,         // Net asset value (USD)\n      \"change_usd\": 203000000,                  // Daily capital change (USD)\n      \"timestamp\": 1705017600000,               // Date (timestamp in milliseconds)\n      \"price_usd\": 42788.9                      // BTC price on that date (USD)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF Flows History

This endpoint provides historical flow data for Bitcoin Exchange-Traded Funds (ETFs), including daily net inflows and outflows in USD, closing prices, and flow breakdowns by individual ETF tickers.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "timestamp": 1704931200000,                   // Date (timestamp in milliseconds)
      "flow_usd": 655300000,                         // Total daily capital flow (USD)
      "price_usd": 46663,                            // BTC current price (USD)
      "etf_flows": [                                 // ETF capital flow breakdown
        {
          "etf_ticker": "GBTC",                      // ETF ticker
          "flow_usd": -95100000                      // Capital outflow (USD)
        },
        {
          "etf_ticker": "IBIT",                      // ETF ticker
          "flow_usd": 111700000                      // Capital inflow (USD)
        },
        {
          "etf_ticker": "FBTC",                      // ETF ticker
          "flow_usd": 227000000                      // Capital inflow (USD)
        }
      ]
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/bitcoin/flow-history": {
      "get": {
        "summary": "ETF Flows History",
        "description": "This API retrieves a list of key status information regarding the history of ETF flows.",
        "operationId": "etf-flows-history",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"timestamp\": 1704931200000,                   // Date (timestamp in milliseconds)\n      \"flow_usd\": 655300000,                         // Total daily capital flow (USD)\n      \"price_usd\": 46663,                            // BTC current price (USD)\n      \"etf_flows\": [                                 // ETF capital flow breakdown\n        {\n          \"etf_ticker\": \"GBTC\",                      // ETF ticker\n          \"flow_usd\": -95100000                      // Capital outflow (USD)\n        },\n        {\n          \"etf_ticker\": \"IBIT\",                      // ETF ticker\n          \"flow_usd\": 111700000                      // Capital inflow (USD)\n        },\n        {\n          \"etf_ticker\": \"FBTC\",                      // ETF ticker\n          \"flow_usd\": 227000000                      // Capital inflow (USD)\n        }\n      ]\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF Premium/Discount History

This endpoint provides historical data on the premium or discount rates of Bitcoin Exchange-Traded Funds (ETFs), including Net Asset Value (NAV), market price, and premium/discount percentages for each ETF ticker.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                                    
  "msg": "success",                               
  "data": [
    {
      "timestamp": 1706227200000,                 // Date (timestamp in milliseconds)
      "list": [
        {
          "ticker": "GBTC",                       // ETF ticker
          "nav_usd": 37.51,                        // Net Asset Value (USD)
          "market_price_usd": 37.51,               // Market price (USD)
          "premium_discount_details": 0            // Premium/Discount percentage
        },
        {
          "ticker": "IBIT",                       // ETF ticker
          "nav_usd": 23.94,                        // Net Asset Value (USD)
          "market_price_usd": 23.99,               // Market price (USD)
          "premium_discount_details": 0.22         // Premium/Discount percentage
        },
        {
          "ticker": "FBTC",                       // ETF ticker
          "nav_usd": 36.720807,                    // Net Asset Value (USD)
          "market_price_usd": 36.75,               // Market price (USD)
          "premium_discount_details": 0.0795       // Premium/Discount percentage
        }
      ]
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/bitcoin/premium-discount/history": {
      "get": {
        "summary": "ETF Premium/Discount History",
        "description": "This API retrieves a list of key status information regarding the historical premium or discount fluctuations of ETFs.",
        "operationId": "bitcoin-etf-premium-discount-history",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "required": false,
            "description": "ETF ticker symbol (e.g., GBTC, IBIT).",
            "schema": {
              "type": "string",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                                    \n  \"msg\": \"success\",                               \n  \"data\": [\n    {\n      \"timestamp\": 1706227200000,                 // Date (timestamp in milliseconds)\n      \"list\": [\n        {\n          \"ticker\": \"GBTC\",                       // ETF ticker\n          \"nav_usd\": 37.51,                        // Net Asset Value (USD)\n          \"market_price_usd\": 37.51,               // Market price (USD)\n          \"premium_discount_details\": 0            // Premium/Discount percentage\n        },\n        {\n          \"ticker\": \"IBIT\",                       // ETF ticker\n          \"nav_usd\": 23.94,                        // Net Asset Value (USD)\n          \"market_price_usd\": 23.99,               // Market price (USD)\n          \"premium_discount_details\": 0.22         // Premium/Discount percentage\n        },\n        {\n          \"ticker\": \"FBTC\",                       // ETF ticker\n          \"nav_usd\": 36.720807,                    // Net Asset Value (USD)\n          \"market_price_usd\": 36.75,               // Market price (USD)\n          \"premium_discount_details\": 0.0795       // Premium/Discount percentage\n        }\n      ]\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF History

This endpoint provides historical data for Bitcoin Exchange-Traded Funds (ETFs), including key information such as market price, Net Asset Value (NAV), premium/discount percentage, shares outstanding, and net assets for each ETF ticker.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                                
  "msg": "success",                          
  "data": [
    {
      "assets_date": 1706486400000,           // Net asset date (timestamp in milliseconds)
      "btc_holdings": 496573.8166,            // BTC holdings
      "market_date": 1706486400000,           // Market price date (timestamp in milliseconds)
      "market_price": 38.51,                  // Market price (USD)
      "name": "Grayscale Bitcoin Trust",      // ETF name
      "nav": 38.57,                           // Net Asset Value per share (USD)
      "net_assets": 21431132778.35,           // Total net assets (USD)
      "premium_discount": -0.16,              // Premium/discount percentage
      "shares_outstanding": 555700100,        // Total shares outstanding
      "ticker": "GBTC"                        // ETF ticker
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/bitcoin/history": {
      "get": {
        "summary": "ETF History",
        "description": "This API retrieves a list of key status information regarding the historical premium or discount fluctuations of ETFs.",
        "operationId": "etf-history",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "required": true,
            "description": "ETF ticker symbol (e.g., GBTC, IBIT).",
            "schema": {
              "type": "string",
              "default": "GBTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                                \n  \"msg\": \"success\",                          \n  \"data\": [\n    {\n      \"assets_date\": 1706486400000,           // Net asset date (timestamp in milliseconds)\n      \"btc_holdings\": 496573.8166,            // BTC holdings\n      \"market_date\": 1706486400000,           // Market price date (timestamp in milliseconds)\n      \"market_price\": 38.51,                  // Market price (USD)\n      \"name\": \"Grayscale Bitcoin Trust\",      // ETF name\n      \"nav\": 38.57,                           // Net Asset Value per share (USD)\n      \"net_assets\": 21431132778.35,           // Total net assets (USD)\n      \"premium_discount\": -0.16,              // Premium/discount percentage\n      \"shares_outstanding\": 555700100,        // Total shares outstanding\n      \"ticker\": \"GBTC\"                        // ETF ticker\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF Price History

This endpoint provides historical price data for Bitcoin Exchange-Traded Funds (ETFs), including open, high, low, and close (OHLC) prices, along with trading volume for each data point.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "message": "success",
  "data": [
    {
      "time": 1731056460000,   // timestamp in milliseconds
      "open": 60.47,                // Opening price
      "high": 60.47,                // Highest price
      "low": 60.47,                 // Lowest price
      "close": 60.47,               // Closing price
      "volume": 100                // Trading volume
    },
    ...
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/bitcoin/price/history": {
      "get": {
        "summary": "ETF Price History",
        "description": "This API retrieves historical price data for ETFs, including open, high, low, and close (OHLC) prices.",
        "operationId": "etf-price-ohlc-history",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "required": true,
            "description": "ETF ticker symbol (e.g., GBTC, IBIT).",
            "schema": {
              "type": "string",
              "default": "GBTC"
            }
          },
          {
            "name": "range",
            "in": "query",
            "required": true,
            "description": "Time range for the data (e.g., 1d,7d,all).",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"message\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1731056460000,   // timestamp in milliseconds\n      \"open\": 60.47,                // Opening price\n      \"high\": 60.47,                // Highest price\n      \"low\": 60.47,                 // Lowest price\n      \"close\": 60.47,               // Closing price\n      \"volume\": 100                // Trading volume\n    },\n    ...\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF Detail

This endpoint provides detailed information on a Bitcoin Exchange-Traded Fund (ETF), including its key attributes and status.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": {
    "ticker_info": {
      "id": 1,                                         // ETF ID
      "ticker": "GBTC",                                // ETF ticker symbol
      "name": "Grayscale Bitcoin Trust ETF",           // ETF name
      "market": "stocks",                              // Market type
      "region": "us",                                  // Region
      "primary_exchange": "ARCX",                      // Primary exchange
      "fund_type": "ETV",                              // Fund type
      "active": "true",                                // Whether the ETF is active
      "currency_name": "usd",                          // Currency name
      "cik_code": "0001588489",                        // CIK code
      "composite_figi": "BBG008748J88",                // Composite FIGI
      "share_class_figi": "BBG008748J97",              // Share class FIGI
      "phone_number": "212-668-1427",                  // Contact phone number
      "tag": "BTC",                                    // Asset tag
      "type2": "Spot",                                 // Additional product type
      "address": {
        "address_1": "{\"address2\":\"4TH FLOOR\",\"city\":\"STAMFORD\",\"address1\":\"290 HARBOR DRIVE\",\"state\":\"CT\",\"postal_code\":\"06902\"}"
      },                                               // Company address (as a JSON string)
      "sic_code": "6221",                              // SIC code
      "sic_description": "COMMODITY CONTRACTS BROKERS & DEALERS", // Industry description
      "ticker_root": "GBTC",                           // Ticker root
      "list_date": 1424822400000,                      // Listing date (timestamp in ms)
      "share_class_shares_outstanding": "240750100",   // Shares outstanding
      "round_lot": "100",                              // Round lot size
      "status": 1,                                     // Status
      "update_time": 1745224505000                     // Last update time (timestamp in ms)
    },
    "market_status": "early_trading",                  // Market status
    "name": "Grayscale Bitcoin Trust ETF",             // ETF name
    "ticker": "GBTC",                                  // ETF ticker
    "type": "stocks",                                  // Market type
    "session": {
      "change": 2.22,                                  // Price change
      "change_percent": 3.309,                         // Change percentage (%)
      "early_trading_change": 2.22,                    // Pre-market change
      "early_trading_change_percent": 3.309,           // Pre-market change percentage (%)
      "close": 67.09,                                  // Previous closing price
      "high": 67.56,                                   // Highest price
      "low": 66.15,                                    // Lowest price
      "open": 66.86,                                   // Opening price
      "volume": 1068092,                               // Trading volume
      "previous_close": 67.09,                         // Previous close
      "price": 69.31                                   // Latest price
    },
    "last_quote": {
      "last_updated": 1745226801708029700,             // Last update time (timestamp in nanoseconds)
      "timeframe": "REAL-TIME",                        // Timeframe type
      "ask": 69.29,                                    // Ask price
      "ask_size": 34,                                  // Ask size
      "ask_exchange": 8,                               // Ask exchange code
      "bid": 69.18,                                    // Bid price
      "bid_size": 3,                                   // Bid size
      "bid_exchange": 11                               // Bid exchange code
    },
    "last_trade": {
      "last_updated": 1745226730467043600,             // Last trade update time (timestamp in nanoseconds)
      "timeframe": "REAL-TIME",                        // Timeframe type
      "id": "62879131651684",                          // Trade ID
      "price": 69.31,                                  // Trade price
      "size": 30,                                      // Trade volume
      "exchange": 12,                                  // Exchange code
      "conditions": [12, 37]                           // Trade condition codes
    },
    "performance": {
      "low_price_52week": 39.56,                       // 52-week low
      "high_price_52week": 86.11,                      // 52-week high
      "high_price_52week_date": 1734238800000,         // 52-week high date (timestamp)
      "low_price_52week_date": 1722744000000,          // 52-week low date (timestamp)
      "ydt_change_percent": -12.23,                    // Year-to-date change (%)
      "year_change_percent": 13.98,                    // 1-year change (%)
      "avg_vol_usd_10d": 518227                        // 10-day average trading value (USD)
    }
  }
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/bitcoin/detail": {
      "get": {
        "summary": "ETF Detail",
        "description": "This API retrieves detailed information on an ETF.",
        "operationId": "etf-detail",
        "parameters": [
          {
            "name": "ticker",
            "in": "query",
            "required": true,
            "description": "ETF ticker symbol (e.g., GBTC, IBIT).",
            "schema": {
              "type": "string",
              "default": "GBTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": {\n    \"ticker_info\": {\n      \"id\": 1,                                         // ETF ID\n      \"ticker\": \"GBTC\",                                // ETF ticker symbol\n      \"name\": \"Grayscale Bitcoin Trust ETF\",           // ETF name\n      \"market\": \"stocks\",                              // Market type\n      \"region\": \"us\",                                  // Region\n      \"primary_exchange\": \"ARCX\",                      // Primary exchange\n      \"fund_type\": \"ETV\",                              // Fund type\n      \"active\": \"true\",                                // Whether the ETF is active\n      \"currency_name\": \"usd\",                          // Currency name\n      \"cik_code\": \"0001588489\",                        // CIK code\n      \"composite_figi\": \"BBG008748J88\",                // Composite FIGI\n      \"share_class_figi\": \"BBG008748J97\",              // Share class FIGI\n      \"phone_number\": \"212-668-1427\",                  // Contact phone number\n      \"tag\": \"BTC\",                                    // Asset tag\n      \"type2\": \"Spot\",                                 // Additional product type\n      \"address\": {\n        \"address_1\": \"{\\\"address2\\\":\\\"4TH FLOOR\\\",\\\"city\\\":\\\"STAMFORD\\\",\\\"address1\\\":\\\"290 HARBOR DRIVE\\\",\\\"state\\\":\\\"CT\\\",\\\"postal_code\\\":\\\"06902\\\"}\"\n      },                                               // Company address (as a JSON string)\n      \"sic_code\": \"6221\",                              // SIC code\n      \"sic_description\": \"COMMODITY CONTRACTS BROKERS & DEALERS\", // Industry description\n      \"ticker_root\": \"GBTC\",                           // Ticker root\n      \"list_date\": 1424822400000,                      // Listing date (timestamp in ms)\n      \"share_class_shares_outstanding\": \"240750100\",   // Shares outstanding\n      \"round_lot\": \"100\",                              // Round lot size\n      \"status\": 1,                                     // Status\n      \"update_time\": 1745224505000                     // Last update time (timestamp in ms)\n    },\n    \"market_status\": \"early_trading\",                  // Market status\n    \"name\": \"Grayscale Bitcoin Trust ETF\",             // ETF name\n    \"ticker\": \"GBTC\",                                  // ETF ticker\n    \"type\": \"stocks\",                                  // Market type\n    \"session\": {\n      \"change\": 2.22,                                  // Price change\n      \"change_percent\": 3.309,                         // Change percentage (%)\n      \"early_trading_change\": 2.22,                    // Pre-market change\n      \"early_trading_change_percent\": 3.309,           // Pre-market change percentage (%)\n      \"close\": 67.09,                                  // Previous closing price\n      \"high\": 67.56,                                   // Highest price\n      \"low\": 66.15,                                    // Lowest price\n      \"open\": 66.86,                                   // Opening price\n      \"volume\": 1068092,                               // Trading volume\n      \"previous_close\": 67.09,                         // Previous close\n      \"price\": 69.31                                   // Latest price\n    },\n    \"last_quote\": {\n      \"last_updated\": 1745226801708029700,             // Last update time (timestamp in nanoseconds)\n      \"timeframe\": \"REAL-TIME\",                        // Timeframe type\n      \"ask\": 69.29,                                    // Ask price\n      \"ask_size\": 34,                                  // Ask size\n      \"ask_exchange\": 8,                               // Ask exchange code\n      \"bid\": 69.18,                                    // Bid price\n      \"bid_size\": 3,                                   // Bid size\n      \"bid_exchange\": 11                               // Bid exchange code\n    },\n    \"last_trade\": {\n      \"last_updated\": 1745226730467043600,             // Last trade update time (timestamp in nanoseconds)\n      \"timeframe\": \"REAL-TIME\",                        // Timeframe type\n      \"id\": \"62879131651684\",                          // Trade ID\n      \"price\": 69.31,                                  // Trade price\n      \"size\": 30,                                      // Trade volume\n      \"exchange\": 12,                                  // Exchange code\n      \"conditions\": [12, 37]                           // Trade condition codes\n    },\n    \"performance\": {\n      \"low_price_52week\": 39.56,                       // 52-week low\n      \"high_price_52week\": 86.11,                      // 52-week high\n      \"high_price_52week_date\": 1734238800000,         // 52-week high date (timestamp)\n      \"low_price_52week_date\": 1722744000000,          // 52-week low date (timestamp)\n      \"ydt_change_percent\": -12.23,                    // Year-to-date change (%)\n      \"year_change_percent\": 13.98,                    // 1-year change (%)\n      \"avg_vol_usd_10d\": 518227                        // 10-day average trading value (USD)\n    }\n  }\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF AUM

This endpoint provides historical Assets Under Management (AUM) data for Bitcoin ETFs

***Cache / Update Frequency:*** every 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "time": 1704153600000,
      "aum_usd": 0
    },
    {
      "time": 1704240000000,
      "aum_usd": 0
    },
    ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/indicators/rsi": {
      "get": {
        "description": "",
        "operationId": "get_new-endpoint",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": " Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "string"
            },
            "description": "Number of results per request.  Default: 1000, Maximum: 4500",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "window",
            "schema": {
              "type": "integer"
            },
            "description": "Window size — defines the number of data points used for indicator calculation (e.g., 14 for RSI)."
          },
          {
            "in": "query",
            "name": "series_type",
            "schema": {
              "type": "string"
            },
            "description": "Price type used in calculation. Supported values: open, high, low, close. Default: close."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF NetAssets History

This endpoint provides historical net assets data for Ethereum-based Exchange-Traded Funds (ETFs).

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "net_assets_usd": 51671409241.39,         // Net asset value (USD)
      "change_usd": 655300000,                  // Daily capital change (USD)
      "timestamp": 1704931200000,               // Date (timestamp in milliseconds)
      "price_usd": 1637.8                      // ETH price on that date (USD)
    },
    {
      "net_assets_usd": 51874409241.39,         // Net asset value (USD)
      "change_usd": 203000000,                  // Daily capital change (USD)
      "timestamp": 1705017600000,               // Date (timestamp in milliseconds)
      "price_usd": 1637.8                      // ETH price on that date (USD)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/ethereum/net-assets/history": {
      "get": {
        "summary": "ETF NetAssets History",
        "description": "This API retrieves the historical net assets data for ETFs (Exchange-Traded Funds)",
        "operationId": "ethereum-etf-netassets-history",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"net_assets_usd\": 51671409241.39,         // Net asset value (USD)\n      \"change_usd\": 655300000,                  // Daily capital change (USD)\n      \"timestamp\": 1704931200000,               // Date (timestamp in milliseconds)\n      \"price_usd\": 1637.8                      // ETH price on that date (USD)\n    },\n    {\n      \"net_assets_usd\": 51874409241.39,         // Net asset value (USD)\n      \"change_usd\": 203000000,                  // Daily capital change (USD)\n      \"timestamp\": 1705017600000,               // Date (timestamp in milliseconds)\n      \"price_usd\": 1637.8                      // ETH price on that date (USD)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Ethereum ETF List

This endpoint provides a list of key status information for Ethereum Exchange-Traded Funds (ETFs).

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "ticker": "ETHA",                                  // ETF ticker
      "name": "iShares Ethereum Trust ETF",              // ETF name
      "region": "us",                                    // Region
      "market_status": "closed",                         // Market status
      "primary_exchange": "XNAS",                        // Primary exchange
      "cik_code": "0002000638",                          // CIK code
      "type": "Spot",                                    // Type
      "market_cap": "544896000.00",                      // Market capitalization
      "list_date": 1721692800000,                        // Listing date
      "shares_outstanding": "28800000",                  // Shares outstanding
      "aum": "",                                         // Assets under management
      "management_fee_percent": "0.25",                  // Management fee percentage
      "last_trade_time": 1722988779939,                  // Last trade time
      "last_quote_time": 1722988799379,                  // Last quote time
      "volume_quantity": 5592645,                        // Volume quantity
      "volume_usd": 106447049.343,                       // Volume in USD
      "price": 18.92,                                    // Market price
      "price_change": 0.67,                              // Price change
      "price_change_percent": 3.67,                      // Price change percentage
      "asset_info": {
        "nav": 18.11,                                  // Net asset value
        "premium_discount": 0.77,                      // Premium/discount
        "holding_quantity": 237882.8821,                 // Holding quantity
        "change_percent_1d": 0,                        // 1-day change percentage
        "change_quantity_1d": 0,                         // 1-day change quantity
        "change_percent_7d": 56.69,                    // 7-day change percentage
        "change_quantity_7d": 86060.9115,                // 7-day change quantity
        "date": "2024-08-05"                           // Data date
      },
      "update_time": 1722995656637                       // Update time
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/ethereum/list": {
      "get": {
        "summary": "Ethereum ETF List",
        "description": "This API retrieves a list of key status information for Ethereum Exchange-Traded Funds (ETFs).",
        "operationId": "ethereum-etf-list",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"ticker\": \"ETHA\",                                  // ETF ticker\n      \"name\": \"iShares Ethereum Trust ETF\",              // ETF name\n      \"region\": \"us\",                                    // Region\n      \"market_status\": \"closed\",                         // Market status\n      \"primary_exchange\": \"XNAS\",                        // Primary exchange\n      \"cik_code\": \"0002000638\",                          // CIK code\n      \"type\": \"Spot\",                                    // Type\n      \"market_cap\": \"544896000.00\",                      // Market capitalization\n      \"list_date\": 1721692800000,                        // Listing date\n      \"shares_outstanding\": \"28800000\",                  // Shares outstanding\n      \"aum\": \"\",                                         // Assets under management\n      \"management_fee_percent\": \"0.25\",                  // Management fee percentage\n      \"last_trade_time\": 1722988779939,                  // Last trade time\n      \"last_quote_time\": 1722988799379,                  // Last quote time\n      \"volume_quantity\": 5592645,                        // Volume quantity\n      \"volume_usd\": 106447049.343,                       // Volume in USD\n      \"price\": 18.92,                                    // Market price\n      \"price_change\": 0.67,                              // Price change\n      \"price_change_percent\": 3.67,                      // Price change percentage\n      \"asset_info\": {\n        \"nav\": 18.11,                                  // Net asset value\n        \"premium_discount\": 0.77,                      // Premium/discount\n        \"holding_quantity\": 237882.8821,                 // Holding quantity\n        \"change_percent_1d\": 0,                        // 1-day change percentage\n        \"change_quantity_1d\": 0,                         // 1-day change quantity\n        \"change_percent_7d\": 56.69,                    // 7-day change percentage\n        \"change_quantity_7d\": 86060.9115,                // 7-day change quantity\n        \"date\": \"2024-08-05\"                           // Data date\n      },\n      \"update_time\": 1722995656637                       // Update time\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF Flows History

This endpoint provides a list of key status information regarding the history of ETF flows.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1721692800000,
      "flow_usd": 106600000,
      "price_usd": 3438.09,
      "etf_flows": [
        {
          "etf_ticker": "ETHA",
          "flow_usd": 266500000
        },
        {
          "etf_ticker": "FETH",
          "flow_usd": 71300000
        },
      ]
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/ethereum/flow-history": {
      "get": {
        "summary": "ETF Flows History",
        "description": "This API retrieves a list of key status information regarding the history of ETF flows.",
        "operationId": "ethereum-etf-flows-history",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"timestamp\": 1721692800000,            // Timestamp\n      \"change_usd\": 106600000,              // Flow in/out (USD)\n      \"price\": 3438.09,                     // Current price\n      \"close_price\": 3481.01,               // Close price\n      \"etf_flows\": [                        // ETF flow list\n        {\n          \"ticker\": \"ETHA\",             // ETF ticker\n          \"change_usd\": 266500000       // ETF flow (USD)\n        },\n        {\n          \"ticker\": \"FETH\",             // ETF ticker\n          \"change_usd\": 71300000        // ETF flow (USD)\n        }\n      ]\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Holdings List

This endpoint provides a list of holdings managed by Grayscale Investments.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "symbol": "ETH",                                  // Token symbol, 
      "primary_market_price": 29.89,                    // Price in the primary market 
      "secondary_market_price": 29.71,                  // Price in the secondary market 
      "premium_rate": -0.6,                             // Premium rate (%),
      "holdings_amount": 2630007.61026,                 // Current holding amount (in tokens)
      "holdings_usd": 4290752215.8347797,               // Total market value of holdings in USD
      "holdings_amount_change_30d": 0,                  // Change in holding amount over the past 30 days (in tokens)
      "holdings_amount_change_7d": 0,                   // Change in holding amount over the past 7 days (in tokens)
      "holdings_amount_change1d": 0,                    // Change in holding amount over the past 1 day (in tokens)
      "close_time": 1721422800000,                      // Market close timestamp (milliseconds)
      "update_time": 1745203812007                      // Data update timestamp (milliseconds)
    },
    {
      "symbol": "ETC",                                  // Token symbol, e.g., ETC = Ethereum Classic
      "primary_market_price": 11.99,                    // Price in the primary market
      "secondary_market_price": 6.63,                   // Price in the secondary market
      "premium_rate": -44.7,                            // Premium rate, currently at a significant discount
      "holdings_amount": 11181376.733556,               // Current holding amount (in tokens)
      "holdings_usd": 181440200.2554132,                // Total market value of holdings in USD
      "holdings_amount_change_30d": -20697.669828,      // Change in holding amount over the past 30 days
      "holdings_amount_change_7d": -4596.123672,        // Change in holding amount over the past 7 days
      "holdings_amount_change1d": 0,                    // Change in holding amount over the past 1 day
      "close_time": 1744923600000,                      // Market close timestamp
      "update_time": 1745203812168                      // Data update timestamp
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/grayscale/holdings-list": {
      "get": {
        "summary": "Holdings List",
        "description": "The API retrieves a list of holdings managed by Grayscale Investments.",
        "operationId": "grayscale-holding-list",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"symbol\": \"ETH\",                                  // Token symbol, e.g., ETH = Ethereum\n      \"primary_market_price\": 29.89,                    // Price in the primary market \n      \"secondary_market_price\": 29.71,                  // Price in the secondary market \n      \"premium_rate\": -0.6,                             // Premium rate (%),\n      \"holdings_amount\": 2630007.61026,                 // Current holding amount (in tokens)\n      \"holdings_usd\": 4290752215.8347797,               // Total market value of holdings in USD\n      \"holdings_amount_change_30d\": 0,                  // Change in holding amount over the past 30 days (in tokens)\n      \"holdings_amount_change_7d\": 0,                   // Change in holding amount over the past 7 days (in tokens)\n      \"holdings_amount_change1d\": 0,                    // Change in holding amount over the past 1 day (in tokens)\n      \"close_time\": 1721422800000,                      // Market close timestamp (milliseconds)\n      \"update_time\": 1745203812007                      // Data update timestamp (milliseconds)\n    },\n    {\n      \"symbol\": \"ETC\",                                  // Token symbol, e.g., ETC = Ethereum Classic\n      \"primary_market_price\": 11.99,                    // Price in the primary market\n      \"secondary_market_price\": 6.63,                   // Price in the secondary market\n      \"premium_rate\": -44.7,                            // Premium rate, currently at a significant discount\n      \"holdings_amount\": 11181376.733556,               // Current holding amount (in tokens)\n      \"holdings_usd\": 181440200.2554132,                // Total market value of holdings in USD\n      \"holdings_amount_change_30d\": -20697.669828,      // Change in holding amount over the past 30 days\n      \"holdings_amount_change_7d\": -4596.123672,        // Change in holding amount over the past 7 days\n      \"holdings_amount_change1d\": 0,                    // Change in holding amount over the past 1 day\n      \"close_time\": 1744923600000,                      // Market close timestamp\n      \"update_time\": 1745203812168                      // Data update timestamp\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Premium History

This endpoint provides historical premium/discount data for Grayscale Investment Trusts relative to their NAV.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Respones Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
     {
      "primary_market_price": [     // Primary market price list
        0.14,
        0.14
        // ...
      ],
      "date_list": [                // Date list (timestamps)
        1380171600000,
        1380258000000
        // ...
      ],
      "secondary_market_price_list": [  // Secondary market price list
        0.57,
        0.53
        // ...
      ],
      "premium_rate_list": [          // Premium rate list
        19.37,
        15.59
        // ...
      ]
    },
      ....
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/grayscale/premium-history": {
      "get": {
        "summary": "Premium History",
        "description": "The API retrieves historical premium/discount data for Grayscale Investment Trusts relative to their NAV.",
        "operationId": "grayscale-premium-history",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Supported values: ETC, LTC, BCH, SOL, XLM, LINK, ZEC, MANA, ZEN, FIL, BAT, LPT",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n     {\n      \"primary_market_price\": [     // Primary market price list\n        0.14,\n        0.14\n        // ...\n      ],\n      \"date_list\": [                // Date list (timestamps)\n        1380171600000,\n        1380258000000\n        // ...\n      ],\n      \"secondary_market_price_list\": [  // Secondary market price list\n        0.57,\n        0.53\n        // ...\n      ],\n      \"premium_rate_list\": [          // Premium rate list\n        19.37,\n        15.59\n        // ...\n      ]\n    },\n      ....\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF Flows History

This endpoint provides a list of key status information regarding the history of ETF flows.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1762473600000,
      "flow_usd": 12700000,
      "price_usd": 155.2,
      "etf_flows": [
        {
          "etf_ticker": "BSOL",
          "flow_usd": 11700000
        },
        {
          "etf_ticker": "VSOL"
        },
        {
          "etf_ticker": "FSOL"
        },
        {
          "etf_ticker": "TSOL"
        },
        {
          "etf_ticker": "GSOL",
          "flow_usd": 1000000
        }
      ]
    },
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/solana/flow-history": {
      "get": {
        "summary": "Copy of ETF Flows History",
        "description": "This API retrieves a list of key status information regarding the history of ETF flows.",
        "operationId": "get_apietfethereumflow-history-1",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"timestamp\": 1721692800000,            // Timestamp\n      \"change_usd\": 106600000,              // Flow in/out (USD)\n      \"price\": 3438.09,                     // Current price\n      \"close_price\": 3481.01,               // Close price\n      \"etf_flows\": [                        // ETF flow list\n        {\n          \"ticker\": \"ETHA\",             // ETF ticker\n          \"change_usd\": 266500000       // ETF flow (USD)\n        },\n        {\n          \"ticker\": \"FETH\",             // ETF ticker\n          \"change_usd\": 71300000        // ETF flow (USD)\n        }\n      ]\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### ETF Flows History

This endpoint provides a list of key status information regarding the history of ETF flows.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1763078400000,
      "flow_usd": 243050000,
      "price_usd": 2.3212,
      "etf_flows": [
        {
          "etf_ticker": "XRPC",
          "flow_usd": 243050000
        },
        {
          "etf_ticker": "XRPZ"
        },
        {
          "etf_ticker": "XRP"
        },
        {
          "etf_ticker": "GXRP"
        }
      ]
    },
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/etf/xrp/flow-history": {
      "get": {
        "summary": "Copy of Copy of ETF Flows History",
        "description": "This API retrieves a list of key status information regarding the history of ETF flows.",
        "operationId": "get_apietfsolanaflow-history-1",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"timestamp\": 1721692800000,            // Timestamp\n      \"change_usd\": 106600000,              // Flow in/out (USD)\n      \"price\": 3438.09,                     // Current price\n      \"close_price\": 3481.01,               // Close price\n      \"etf_flows\": [                        // ETF flow list\n        {\n          \"ticker\": \"ETHA\",             // ETF ticker\n          \"change_usd\": 266500000       // ETF flow (USD)\n        },\n        {\n          \"ticker\": \"FETH\",             // ETF ticker\n          \"change_usd\": 71300000        // ETF flow (USD)\n        }\n      ]\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coin RSI List

This endpoint provides the Relative Strength Index (RSI) values for multiple cryptocurrencies across different timeframes.

***Cache / Update Frequency:*** every 10 second for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ❌       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "symbol": "BTC",                                  // Token symbol, e.g., BTC = Bitcoin
      "rsi_15m": 54.71,                                 // RSI (Relative Strength Index) over 15 minutes
      "price_change_percent_15m": 0.04,                 // Price change percentage over 15 minutes
      "rsi_1h": 71.91,                                  // RSI over 1 hour
      "price_change_percent_1h": -0.23,                 // Price change percentage over 1 hour
      "rsi_4h": 72.12,                                  // RSI over 4 hours
      "price_change_percent_4h": -0.09,                 // Price change percentage over 4 hours
      "rsi_12h": 62.33,                                 // RSI over 12 hours
      "price_change_percent_12h": 2.72,                 // Price change percentage over 12 hours
      "rsi_24h": 57.88,                                 // RSI over 24 hours
      "price_change_percent_24h": 3.4,                  // Price change percentage over 24 hours
      "rsi_1w": 52.04,                                  // RSI over 1 week
      "price_change_percent_1w": 2.6,                   // Price change percentage over 1 week
      "current_price": 87348.6                          // Current market price
    },
    {
      "symbol": "ETH",                                  // Token symbol, e.g., ETH = Ethereum
      "rsi_15m": 54.35,                                 // RSI over 15 minutes
      "price_change_percent_15m": -0.13,                // Price change percentage over 15 minutes
      "rsi_1h": 67.93,                                  // RSI over 1 hour
      "price_change_percent_1h": -0.26,                 // Price change percentage over 1 hour
      "rsi_4h": 63.6,                                   // RSI over 4 hours
      "price_change_percent_4h": 0.2,                   // Price change percentage over 4 hours
      "rsi_12h": 52.09,                                 // RSI over 12 hours
      "price_change_percent_12h": 3.41,                 // Price change percentage over 12 hours
      "rsi_24h": 45.03,                                 // RSI over 24 hours
      "price_change_percent_24h": 3.27,                 // Price change percentage over 24 hours
      "rsi_1w": 33.31,                                  // RSI over 1 week
      "price_change_percent_1w": 3.45,                  // Price change percentage over 1 week
      "current_price": 1641.36                          // Current market price
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/rsi/list": {
      "get": {
        "summary": "RSI List",
        "description": "The API retrieves Relative Strength Index (RSI) values for multiple cryptocurrencies over different timeframes",
        "operationId": "futures-rsi-list",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"symbol\": \"BTC\",                                  // Token symbol, e.g., BTC = Bitcoin\n      \"rsi_15m\": 54.71,                                 // RSI (Relative Strength Index) over 15 minutes\n      \"price_change_percent_15m\": 0.04,                 // Price change percentage over 15 minutes\n      \"rsi_1h\": 71.91,                                  // RSI over 1 hour\n      \"price_change_percent_1h\": -0.23,                 // Price change percentage over 1 hour\n      \"rsi_4h\": 72.12,                                  // RSI over 4 hours\n      \"price_change_percent_4h\": -0.09,                 // Price change percentage over 4 hours\n      \"rsi_12h\": 62.33,                                 // RSI over 12 hours\n      \"price_change_percent_12h\": 2.72,                 // Price change percentage over 12 hours\n      \"rsi_24h\": 57.88,                                 // RSI over 24 hours\n      \"price_change_percent_24h\": 3.4,                  // Price change percentage over 24 hours\n      \"rsi_1w\": 52.04,                                  // RSI over 1 week\n      \"price_change_percent_1w\": 2.6,                   // Price change percentage over 1 week\n      \"current_price\": 87348.6                          // Current market price\n    },\n    {\n      \"symbol\": \"ETH\",                                  // Token symbol, e.g., ETH = Ethereum\n      \"rsi_15m\": 54.35,                                 // RSI over 15 minutes\n      \"price_change_percent_15m\": -0.13,                // Price change percentage over 15 minutes\n      \"rsi_1h\": 67.93,                                  // RSI over 1 hour\n      \"price_change_percent_1h\": -0.26,                 // Price change percentage over 1 hour\n      \"rsi_4h\": 63.6,                                   // RSI over 4 hours\n      \"price_change_percent_4h\": 0.2,                   // Price change percentage over 4 hours\n      \"rsi_12h\": 52.09,                                 // RSI over 12 hours\n      \"price_change_percent_12h\": 3.41,                 // Price change percentage over 12 hours\n      \"rsi_24h\": 45.03,                                 // RSI over 24 hours\n      \"price_change_percent_24h\": 3.27,                 // Price change percentage over 24 hours\n      \"rsi_1w\": 33.31,                                  // RSI over 1 week\n      \"price_change_percent_1w\": 3.45,                  // Price change percentage over 1 week\n      \"current_price\": 1641.36                          // Current market price\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pair RSI

This endpoint provides RSI values for trading pairs .

***Cache / Update Frequency:*** Real time for all the API plans..

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1759287600000,
      "rsi_value": 59.32633395
    },
    {
      "time": 1759291200000,
      "rsi_value": 60.90396216
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/indicators/rsi": {
      "get": {
        "description": "",
        "operationId": "get_new-endpoint",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": " Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "string"
            },
            "description": "Number of results per request.  Default: 1000, Maximum: 4500",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "window",
            "schema": {
              "type": "integer"
            },
            "description": "Window size — defines the number of data points used for indicator calculation (e.g., 14 for RSI)."
          },
          {
            "in": "query",
            "name": "series_type",
            "schema": {
              "type": "string"
            },
            "description": "Price type used in calculation. Supported values: open, high, low, close. Default: close."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Moving Average (MA)

This endpoint provides Moving Average (MA) for trading pairs .

***Cache / Update Frequency:*** Real time for all the API plans..

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1759287600000,
      "ma_value": 114209.64
    },
    {
      "time": 1759291200000,
      "ma_value": 114200.6
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/indicators/ma": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesindicatorsrsi-1",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": " Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "string"
            },
            "description": "Number of results per request.  Default: 1000, Maximum: 4500",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "window",
            "schema": {
              "type": "integer"
            },
            "description": "Window size — defines the number of data points used for indicator calculation (e.g., 10 for MA)."
          },
          {
            "in": "query",
            "name": "series_type",
            "schema": {
              "type": "string"
            },
            "description": "Price type used in calculation. Supported values: open, high, low, close. Default: close."
          }
        ],
        "summary": "Copy of "
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exponential Moving Average (EMA)

This endpoint provides Exponential Moving Average (EMA) for trading pairs .

***Cache / Update Frequency:*** Real time for all the API plans..

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1759287600000,
      "ema_value": 114209.64
    },
    {
      "time": 1759291200000,
      "ema_value": 114200.6
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/indicators/ema": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesindicatorsma-1",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": " Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "string"
            },
            "description": "Number of results per request.  Default: 1000, Maximum: 4500",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "window",
            "schema": {
              "type": "integer"
            },
            "description": "Window size — defines the number of data points used for indicator calculation (e.g., 10 for EMA)."
          },
          {
            "in": "query",
            "name": "series_type",
            "schema": {
              "type": "string"
            },
            "description": "Price type used in calculation. Supported values: open, high, low, close. Default: close."
          }
        ],
        "summary": "Copy of Copy of "
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bollinger Bands (BOLL)

This endpoint provides Bollinger Bands (BOLL) for trading pairs .

***Cache / Update Frequency:*** Real time for all the API plans..

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1759287600000,
      "mb_value": 114209.633,
      "ub_value": 114626.49,
      "lb_value": 113792.776
    },
    {
      "time": 1759291200000,
      "mb_value": 114200.6,
      "ub_value": 114611.931,
      "lb_value": 113789.269
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/indicators/boll": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesindicatorsema-2",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": " Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "string"
            },
            "description": "Number of results per request.  Default: 1000, Maximum: 4500",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "series_type",
            "schema": {
              "type": "string"
            },
            "description": "Price type used in calculation. Supported values: open, high, low, close. Default: close."
          },
          {
            "in": "query",
            "name": "window",
            "schema": {
              "type": "integer"
            },
            "description": "Window size — defines the number of data points used for indicator calculation (e.g., 20 for BOLL)."
          },
          {
            "in": "query",
            "name": "mult",
            "schema": {
              "type": "number",
              "format": "double"
            },
            "description": "mult: Standard deviation multiplier that defines the width of the Bollinger Bands. Default is 2."
          }
        ],
        "summary": "Copy of Copy of Copy of "
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Moving Average Convergence Divergence (MACD)

This endpoint provides Moving Average Convergence Divergence (MACD) for trading pairs .

***Cache / Update Frequency:*** Real time for all the API plans..

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1759352400000,
      "macd_value": 1200.54
    },
    {
      "time": 1759356000000,
      "macd_value": 1175.91
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/indicators/macd": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesindicatorsema-1",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": " Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation.  Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "string"
            },
            "description": "Number of results per request.  Default: 1000, Maximum: 4500",
            "required": false
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "series_type",
            "schema": {
              "type": "string"
            },
            "description": "Price type used in calculation. Supported values: open, high, low, close. Default: close."
          },
          {
            "in": "query",
            "name": "fast_window",
            "schema": {
              "type": "integer"
            },
            "description": "Fast period window size used for indicator calculation (e.g., 12 for MACD)."
          },
          {
            "in": "query",
            "name": "slow_window",
            "schema": {
              "type": "integer"
            },
            "description": "Slow period window size used for indicator calculation (e.g., 26 for MACD)."
          },
          {
            "in": "query",
            "name": "signal_window",
            "schema": {
              "type": "integer"
            },
            "description": "Signal line window size used to smooth the fast–slow difference (e.g., 9 for MACD)."
          }
        ],
        "summary": "Copy of Copy of Copy of "
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Futures Basis

This endpoint provides historical futures basis data, including open and close basis rates and their corresponding annualized percentage changes over time.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1741629600000,            // Timestamp (in milliseconds)
      "open_basis": 0.0504,             // Opening basis (%) - the basis at the start of the interval
      "close_basis": 0.0445,            // Closing basis (%) - the basis at the end of the interval
      "open_change": 39.5,              // Percentage change in basis at opening compared to previous period
      "close_change": 34.56             // Percentage change in basis at closing compared to previous period
    },
    {
      "time": 1741633200000,            // Timestamp (in milliseconds)
      "open_basis": 0.0446,             // Opening basis (%)
      "close_basis": 0.03,              // Closing basis (%)
      "open_change": 34.65,             // Opening basis change (%)
      "close_change": 23.74             // Closing basis change (%)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/basis/history": {
      "get": {
        "description": "",
        "operationId": "get_apifuturesbasishistory",
        "responses": {
          "200": {
            "description": "",
            "content": {
              "application/json": {
                "examples": {
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1741629600000,            // Timestamp (in milliseconds)\n      \"open_basis\": 0.0504,             // Opening basis (%) - the basis at the start of the interval\n      \"close_basis\": 0.0445,            // Closing basis (%) - the basis at the end of the interval\n      \"open_change\": 39.5,              // Percentage change in basis at opening compared to previous period\n      \"close_change\": 34.56             // Percentage change in basis at closing compared to previous period\n    },\n    {\n      \"time\": 1741633200000,            // Timestamp (in milliseconds)\n      \"open_basis\": 0.0446,             // Opening basis (%)\n      \"close_basis\": 0.03,              // Closing basis (%)\n      \"open_change\": 34.65,             // Opening basis change (%)\n      \"close_change\": 23.74             // Closing basis change (%)\n    }\n  ]\n}\n"
                  }
                }
              }
            }
          }
        },
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "1h"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "string",
              "default": "10"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "string",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "string",
              "default": ""
            }
          }
        ],
        "security": [
          {
            "sec0": []
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Whale Index

This endpoint provides historical Whale Index data.

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1665532800000,
      "whale_index_value": -184.8
    },
    {
      "time": 1665619200000,
      "whale_index_value": -118.965
    },
    {
      "time": 1665705600000,
      "whale_index_value": -58.795
    },
    {
      "time": 1665792000000,
      "whale_index_value": -84.095
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/whale-index/history": {
      "get": {
        "description": "",
        "operationId": "get_apifutureswhale-indexhistory",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'supported-exchange-pair' API.",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default 1000, Max 1000",
            "schema": {
              "type": "integer",
              "default": "1000"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "default": ""
            }
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### CGDI Index

This endpoint provides historical CGDI (CoinGlass Derivatives Index) data

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1704067200000,
      "cgdi_index_value": 1000
    },
    {
      "time": 1704153600000,
      "cgdi_index_value": 1053.2551
    },
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/cgdi-index/history  ": {
      "get": {
        "description": "",
        "operationId": "get_apifuturescgdi-indexhistory  ",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### CDRI Index

This endpoint provides historical CDRI (CoinGlass Derivatives Risk Index) data.

***Cache / Update Frequency:*** every 1 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1646438400000,
      "cdri_index_value": 50
    },
    {
      "time": 1646524800000,
      "cdri_index_value": 47
    },
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/cdri-index/history ": {
      "get": {
        "description": "",
        "operationId": "get_apifuturescdri-indexhistory ",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Average True Range

This endpoint provides Average True Range (ATR) for trading pairs.

***Cache / Update Frequency:*** Real time for all the API plans..

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "time": 1765522800000,
      "avg_true_range_value": 830.736
    },
    {
      "time": 1765526400000,
      "avg_true_range_value": 799.548
    },
    {
      "time": 1765530000000,
      "avg_true_range_value": 775.838
    }
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures/indicators/avg-true-range": {
      "get": {
        "description": "",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "Futures exchange names (e.g., Binance, OKX) .Retrieve supported exchanges via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTCUSDT"
            },
            "description": "Trading pair (e.g., BTCUSDT). Retrieve supported pairs via the 'support-exchange-pair' API.",
            "required": true
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "description": "Time interval for data aggregation. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w",
            "required": true
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per request. Default: 1000 Max:1000"
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "window",
            "schema": {
              "type": "integer"
            },
            "description": "Window size — defines the number of data points used for indicator calculation (e.g., 14 for ATR)."
          }
        ],
        "operationId": "get_api-futures-indicators-avg-true-range"
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Coinbase Premium Index

This endpoint provides the Coinbase Bitcoin Premium Index, which indicates the price difference between Bitcoin on Coinbase Pro and Binance.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

<br />

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1658880000,         // Timestamp (in seconds)
      "premium": 5.55,            // Premium amount (USD)
      "premium_rate": 0.0261      // Premium rate (e.g., 0.0261 = 2.61%)

    },
    {
       "time": 1658880000,         // Timestamp (in seconds)
       "premium": 5.55,            // Premium amount (USD)
       "premium_rate": 0.0261      // Premium rate (e.g., 0.0261 = 2.61%)

    }
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/coinbase-premium-index": {
      "get": {
        "summary": "Coinbase Premium Index",
        "description": "This API retrieves the Coinbase Bitcoin Premium Index, indicating the price difference between Bitcoin on Coinbase Pro and Binance",
        "operationId": "coinbase-premium-index",
        "parameters": [
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n   \"time\": 1658880000,         // Timestamp (in seconds)\n  \"premium\": 5.55,            // Premium amount (USD)\n  \"premium_rate\": 0.0261      // Premium rate (e.g., 0.0261 = 2.61%)\n\n    },\n    {\n    \"time\": 1658880000,         // Timestamp (in seconds)\n  \"premium\": 5.55,            // Premium amount (USD)\n  \"premium_rate\": 0.0261      // Premium rate (e.g., 0.0261 = 2.61%)\n\n    }\n  ]\n}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitfinex Margin Long/Short

This endpoint provides data on margin long and short positions from Bitfinex.

***Cache / Update Frequency:*** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans          | Hobbyist | Startup  | Standard | Professional | Enterprise |
| :------------- | :------- | :------- | :------- | :----------- | :--------- |
| Available      | ✅        | ✅        | ✅        | ✅            | ✅          |
| interval Limit | ​`>=4h`  | ​`>=30m` | No Limit | No Limit     | No Limit   |

<br />

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "time": 1658880000,              // Timestamp, representing the data's corresponding time point
      "long_quantity": 104637.94,       // Long position quantity
      "short_quantity": 2828.53        // Short position quantity
    },
    {
      "time": 1658966400,              // Timestamp, representing the data's corresponding time point
      "long_quantity": 105259.46,       // Long position quantity
      "short_quantity": 2847.84        // Short position quantity
    }
    // More data entries...
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/bitfinex-margin-long-short": {
      "get": {
        "summary": "Bitfinex Margin Long/Short",
        "description": "This API retrieves data on margin long and short positions from Bitfinex.",
        "operationId": "bitfinex-margin-long-short",
        "parameters": [
          {
            "name": "symbol",
            "in": "query",
            "description": "BTC,ETH",
            "required": true,
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": ""
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "1d"
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"time\": 1658880000,              // Timestamp, representing the data's corresponding time point\n      \"long_quantity\": 104637.94,       // Long position quantity\n      \"short_quantity\": 2828.53        // Short position quantity\n    },\n    {\n      \"time\": 1658966400,              // Timestamp, representing the data's corresponding time point\n      \"long_quantity\": 105259.46,       // Long position quantity\n      \"short_quantity\": 2847.84        // Short position quantity\n    }\n    // More data entries...\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Borrow Interest Rate

This endpoint provides daily borrowing interest rates for cryptocurrencies.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

<br />

##### Response Data

```json
{
  "code": "0",                             
  "msg": "success",                         
  "data": [
    {
      "time": 1741636800,                  // Timestamp (in seconds)
      "interest_rate": 0.002989            // daily Interest rate
    },
    {
      "time": 1741640400,                  // Timestamp (in seconds)
      "interest_rate": 0.002989            // daily Interest rate
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/borrow-interest-rate/history": {
      "get": {
        "summary": "Borrow Interest Rate",
        "description": "The API retrieves borrowing interest rates for cryptocurrencies.",
        "operationId": "borrow-interest-rate",
        "parameters": [
          {
            "name": "exchange",
            "in": "query",
            "required": true,
            "description": "Exchange name  support:Binance ,OKX,Bybit ",
            "schema": {
              "type": "string",
              "default": "Binance"
            }
          },
          {
            "name": "symbol",
            "in": "query",
            "required": true,
            "description": "Trading coin (e.g., BTC). Retrieve supported coins via the 'supported-coins' API.",
            "schema": {
              "type": "string",
              "default": "BTC"
            }
          },
          {
            "name": "interval",
            "in": "query",
            "required": true,
            "description": "Data aggregation time interval. Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w.",
            "schema": {
              "type": "string",
              "default": "h1"
            }
          },
          {
            "name": "limit",
            "in": "query",
            "required": false,
            "description": "Number of results per request. Default: 1000, Maximum: 1000.",
            "schema": {
              "type": "integer",
              "format": "int32",
              "default": 500
            }
          },
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": " Start timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": 1706089927315
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds (e.g., 1641522717000).",
            "schema": {
              "type": "integer",
              "format": "int64",
              "default": ""
            }
          }
        ],
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                             \n  \"msg\": \"success\",                         \n  \"data\": [\n    {\n      \"time\": 1741636800,                  // Timestamp (in seconds)\n      \"interest_rate\": 0.002989            // Interest rate\n    },\n    {\n      \"time\": 1741640400,                  // Timestamp (in seconds)\n      \"interest_rate\": 0.002989            // Interest rate\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### AHR999

This endpoint provides data for AHR999, including the average value, AHR999 value, and corresponding values for different dates.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "date_string": "2011/02/01",            // Date in string format (YYYY/MM/DD)
      "average_price": 0.1365,                // Average price on the given date
      "ahr999_value": 4.441692296429609,      // AHR999 index value
      "current_value": 0.626                  // Current value on the given date
    },
    {
      "date_string": "2011/02/02",            // Date in string format (YYYY/MM/DD)
      "average_price": 0.1383,                // Average price on the given date
      "ahr999_value": 5.642181244439729,      // AHR999 index value
      "current_value": 0.713                  // Current value on the given date
    }
    // More data entries...
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/ahr999": {
      "get": {
        "summary": "AHR999",
        "description": "",
        "operationId": "ahr999",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"date_string\": \"2011/02/01\",            // Date in string format (YYYY/MM/DD)\n      \"average_price\": 0.1365,                // Average price on the given date\n      \"ahr999_value\": 4.441692296429609,      // AHR999 index value\n      \"current_value\": 0.626                  // Current value on the given date\n    },\n    {\n      \"date_string\": \"2011/02/02\",            // Date in string format (YYYY/MM/DD)\n      \"average_price\": 0.1383,                // Average price on the given date\n      \"ahr999_value\": 5.642181244439729,      // AHR999 index value\n      \"current_value\": 0.713                  // Current value on the given date\n    }\n    // More data entries...\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bull Market Peak Indicators

This endpoint provides a list of Bull Market Peak Indicators

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "indicator_name": "Bitcoin Ahr999 Index",  // Indicator name
      "current_value": "0.78",                  // Current value
      "target_value": "4",                      // Target value
      "previous_value": "0.77",                 // Previous value
      "change_value": "0.0009811160359081",     // Change value
      "comparison_type": ">=",                  // Comparison type
      "hit_status": false                       // Hit status (whether the target condition is met)
    },
    {
      "indicator_name": "Pi Cycle Top Indicator",  // Indicator name
      "current_value": "85073.0",                  // Current value
      "target_value": "154582",                    // Target value
      "previous_value": "85127.0",                 // Previous value
      "change_value": "-54.0",                     // Change value
      "comparison_type": ">=",                     // Comparison type
      "hit_status": false                          // Hit status (whether the target condition is met)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/bull-market-peak-indicator": {
      "get": {
        "summary": "Bull Market Peak Indicators",
        "description": "",
        "operationId": "bull-market-peak-indicator",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": ""
                  },
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"indicator_name\": \"Bitcoin Ahr999 Index\",  // Indicator name\n      \"current_value\": \"0.78\",                  // Current value\n      \"target_value\": \"4\",                      // Target value\n      \"previous_value\": \"0.77\",                 // Previous value\n      \"change_value\": \"0.0009811160359081\",     // Change value\n      \"comparison_type\": \">=\",                  // Comparison type\n      \"hit_status\": false                       // Hit status (whether the target condition is met)\n    },\n    {\n      \"indicator_name\": \"Pi Cycle Top Indicator\",  // Indicator name\n      \"current_value\": \"85073.0\",                  // Current value\n      \"target_value\": \"154582\",                    // Target value\n      \"previous_value\": \"85127.0\",                 // Previous value\n      \"change_value\": \"-54.0\",                     // Change value\n      \"comparison_type\": \">=\",                     // Comparison type\n      \"hit_status\": false                          // Hit status (whether the target condition is met)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Puell-Multiple

This endpoint provides the Puell-Multiple index, which includes data on buy and sell quantities, the price, and the Puell-Multiple value at specific timestamps.

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                              
  "msg": "success",                        
  "data": [
    {
      "timestamp": 1282003200000,           // Timestamp (in milliseconds)
      "price": 0.07,                         // Price on the given day
      "puell_multiple": 1                   // Puell Multiple value
    },
    {
      "timestamp": 1282089600000,           // Timestamp (in milliseconds)
      "price": 0.068,                        // Price on the given day
      "puell_multiple": 1.0007745933384973  // Puell Multiple value
    }
    ...
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/puell-multiple": {
      "get": {
        "summary": "Puell-Multiple",
        "description": "",
        "operationId": "puell-multiple",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                              \n  \"msg\": \"success\",                        \n  \"data\": [\n    {\n      \"timestamp\": 1282003200000,           // Timestamp (in milliseconds)\n      \"price\": 0.07,                         // Price on the given day\n      \"puell_multiple\": 1                   // Puell Multiple value\n    },\n    {\n      \"timestamp\": 1282089600000,           // Timestamp (in milliseconds)\n      \"price\": 0.068,                        // Price on the given day\n      \"puell_multiple\": 1.0007745933384973  // Puell Multiple value\n    }\n    ...\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Stock-to-Flow Model

This endpoint provides data for the Stock-to-Flow model, including the price and the number of days remaining until the next halving event for specific timestamps.

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "timestamp": 1282003200000,       // Timestamp (in milliseconds)
      "price": 0.07,                     // Price on the given day
      "next_halving": 834               // Days remaining until the next halving
    },
    {
      "timestamp": 1282089600000,       // Timestamp (in milliseconds)
      "price": 0.068,                    // Price on the given day
      "next_halving": 833               // Days remaining until the next halving
    }

  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/stock-flow": {
      "get": {
        "summary": "Stock-to-Flow Model",
        "description": "",
        "operationId": "stock-flow",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"timestamp\": 1282003200000,       // Timestamp (in milliseconds)\n      \"price\": 0.07,                     // Price on the given day\n      \"next_halving\": 834               // Days remaining until the next halving\n    },\n    {\n      \"timestamp\": 1282089600000,       // Timestamp (in milliseconds)\n      \"price\": 0.068,                    // Price on the given day\n      \"next_halving\": 833               // Days remaining until the next halving\n    }\n\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Pi Cycle Top Indicator

This endpoint provides data for the Pi Cycle Top Indicator, including the 111-day moving average (ma110), the 350-day moving average multiplied by 2 (ma350Mu2), and the price at specific timestamps.

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                             
  "msg": "success",                       
  "data": [
    {
      "ma_110": 0.07,                     // 110-day moving average price
      "timestamp": 1282003200000,        // Timestamp (milliseconds)
      "ma_350_mu_2": 0.14,               // 2x value of 350-day moving average
      "price": 0.07                      // Daily price
    },
    {
      "ma_110": 0.069,                   // 110-day moving average price
      "timestamp": 1282089600000,        // Timestamp (milliseconds)
      "ma_350_mu_2": 0.138,              // 2x value of 350-day moving average
      "price": 0.068                     // Daily price
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/pi-cycle-indicator": {
      "get": {
        "summary": "Pi Cycle Top Indicator",
        "description": "",
        "operationId": "pi",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                             \n  \"msg\": \"success\",                       \n  \"data\": [\n    {\n      \"ma_110\": 0.07,                     // 110-day moving average price\n      \"timestamp\": 1282003200000,        // Timestamp (milliseconds)\n      \"ma_350_mu_2\": 0.14,               // 2x value of 350-day moving average\n      \"price\": 0.07                      // Daily price\n    },\n    {\n      \"ma_110\": 0.069,                   // 110-day moving average price\n      \"timestamp\": 1282089600000,        // Timestamp (milliseconds)\n      \"ma_350_mu_2\": 0.138,              // 2x value of 350-day moving average\n      \"price\": 0.068                     // Daily price\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Golden-Ratio-Multiplier

This endpoint provides data for the Golden Ratio Multiplier

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "low_bull_high_2": 0.14,                       // Bull market low-high ratio coefficient
      "timestamp": 1282003200000,                    // Timestamp (in milliseconds)
      "price": 0.07,                                 // Current price
      "ma_350": 0.07,                                // 350-day moving average
      "accumulation_high_1_6": 0.11200000000000002,  // Accumulation high ratio (1/6 golden ratio)
      "x_3": 0.21000000000000002,                    // Golden ratio multiple x3
      "x_5": 0.35000000000000003,                    // Golden ratio multiple x5
      "x_8": 0.56,                                   // Golden ratio multiple x8
      "x_13": 0.9100000000000001,                    // Golden ratio multiple x13
      "x_21": 1.4700000000000002                     // Golden ratio multiple x21
    },
    ...
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/golden-ratio-multiplier": {
      "get": {
        "summary": "Golden-Ratio-Multiplier",
        "description": "",
        "operationId": "golden-ratio-multiplier",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"low_bull_high_2\": 0.14,                       // Bull market low-high ratio coefficient\n      \"timestamp\": 1282003200000,                    // Timestamp (in milliseconds)\n      \"price\": 0.07,                                 // Current price\n      \"ma_350\": 0.07,                                // 350-day moving average\n      \"accumulation_high_1_6\": 0.11200000000000002,  // Accumulation high ratio (1/6 golden ratio)\n      \"x_3\": 0.21000000000000002,                    // Golden ratio multiple x3\n      \"x_5\": 0.35000000000000003,                    // Golden ratio multiple x5\n      \"x_8\": 0.56,                                   // Golden ratio multiple x8\n      \"x_13\": 0.9100000000000001,                    // Golden ratio multiple x13\n      \"x_21\": 1.4700000000000002                     // Golden ratio multiple x21\n    },\n    ...\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Profitable Days

This endpoint provides data for the Bitcoin Profitable Days

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                              
  "msg": "success",                        
  "data": [
    {
      "side": 1,                              // Trade direction, 1 represents buy, 0 represents sell
      "timestamp": 1282003200000,             // Timestamp (in milliseconds)
      "price": 0.07                           // Price
    },
    {
      "timestamp": 1282089600000,             // Timestamp (in milliseconds)
      "price": 0.068,                         // Price
      "side": 1                               // Trade direction, 1 represents buy, 0 represents sell
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin/profitable-days": {
      "get": {
        "summary": "Bitcoin Profitable Days",
        "description": "",
        "operationId": "bitcoin-profitable-days",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                              \n  \"msg\": \"success\",                        \n  \"data\": [\n    {\n      \"side\": 1,                              // Trade direction, 1 represents buy, 0 represents sell\n      \"timestamp\": 1282003200000,             // Timestamp (in milliseconds)\n      \"price\": 0.07                           // Price\n    },\n    {\n      \"timestamp\": 1282089600000,             // Timestamp (in milliseconds)\n      \"price\": 0.068,                         // Price\n      \"side\": 1                               // Trade direction, 1 represents buy, 0 represents sell\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin-Rainbow-Chart

This endpoint provides data for the Bitcoin Rainbow Chart

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                              
  "msg": "success",                        
  "data": [
    [
      0.07,                                 // Current price
      0.033065,                             // Minimum value of shadow
      0.044064,                             // First layer
      0.059892,                             // Second layer
      0.082219,                             // Third layer
      0.110996,                             // Fourth layer
      0.149845,                             // Fifth layer
      0.205865,                             // Sixth layer
      0.283454,                             // Seventh layer
      0.380525,                             // Eighth layer
      0.517626,                             // Ninth layer
      1282003200000                        // Timestamp
    ]
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin/rainbow-chart": {
      "get": {
        "summary": "Bitcoin-Rainbow-Chart",
        "description": "",
        "operationId": "bitcoin-rainbow-chart",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                              \n  \"msg\": \"success\",                        \n  \"data\": [\n    [\n      0.07,                                 // Current price\n      0.033065,                             // Minimum value of shadow\n      0.044064,                             // First layer\n      0.059892,                             // Second layer\n      0.082219,                             // Third layer\n      0.110996,                             // Fourth layer\n      0.149845,                             // Fifth layer\n      0.205865,                             // Sixth layer\n      0.283454,                             // Seventh layer\n      0.380525,                             // Eighth layer\n      0.517626,                             // Ninth layer\n      1282003200000                        // Timestamp\n    ]\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Crypto Fear & Greed Index

This endpoint provides data for the Crypto Fear & Greed Index

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                             
  "msg": "success",                        
  "data": [
    {
      "data_list": [4611285.1141, ...],         // Fear and Greed Index values
      "price_list": [4788636.51145, ...],         // Corresponding price data
      "time_list": [1636588800, ...]        // Timestamps
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/fear-greed-history": {
      "get": {
        "summary": "Crypto Fear & Greed Index",
        "description": "",
        "operationId": "cryptofear-greedindex",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                             \n  \"msg\": \"success\",                        \n  \"data\": [\n    {\n      \"data_list\": [4611285.1141, ...],         // Fear and Greed Index values\n      \"price_list\": [4788636.51145, ...],         // Corresponding price data\n      \"time_list\": [1636588800, ...]        // Timestamps\n    }\n  ]\n}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### StableCoin MarketCap History

This endpoint provides data for the StableCoin MarketCap History

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                             
  "msg": "success",                        
  "data": [
    {
      "data_list": [4611285.1141, ...],         // List of values
      "price_list": [, ...],                    // List of prices
      "time_list": [1636588800, ...]            // List of timestamps
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/stableCoin-marketCap-history": {
      "get": {
        "summary": "StableCoin MarketCap History",
        "description": "",
        "operationId": "stablecoin-marketcap-history",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                             \n  \"msg\": \"success\",                        \n  \"data\": [\n    {\n      \"data_list\": [4611285.1141, ...],         // List of values\n      \"price_list\": [, ...],                    // List of prices\n      \"time_list\": [1636588800, ...]            // List of timestamps\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Bubble Index

This endpoint provides data for the Bitcoin Bubble Index

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "msg": "success",
  "data": [
    {
      "price": 0.0495,                          // Current price
      "bubble_index": -29.59827206,             // Bubble index
      "google_trend_percent": 0.0287,           // Google trend percentage
      "mining_difficulty": 181.543,             // Mining difficulty
      "transaction_count": 235,                 // Transaction count
      "address_send_count": 390,                // Address send count
      "tweet_count": 0,                         // Tweet count
      "date_string": "2010-07-17"               // Date string
    },
    {
      "price": 0.0726,                          // Current price
      "bubble_index": -29.30591863,             // Bubble index
      "google_trend_percent": 0.0365,           // Google trend percentage
      "mining_difficulty": 181.543,             // Mining difficulty
      "transaction_count": 248,                 // Transaction count
      "address_send_count": 424,                // Address send count
      "tweet_count": 0,                         // Tweet count
      "date_string": "2010-07-18"               // Date string
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin/bubble-index": {
      "get": {
        "summary": "Bitcoin Bubble Index",
        "description": "",
        "operationId": "bitcoin-bubble-index",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",\n  \"msg\": \"success\",\n  \"data\": [\n    {\n      \"price\": 0.0495,                          // Current price\n      \"bubble_index\": -29.59827206,             // Bubble index\n      \"google_trend_percent\": 0.0287,           // Google trend percentage\n      \"mining_difficulty\": 181.543,             // Mining difficulty\n      \"transaction_count\": 235,                 // Transaction count\n      \"address_send_count\": 390,                // Address send count\n      \"tweet_count\": 0,                         // Tweet count\n      \"date_string\": \"2010-07-17\"               // Date string\n    },\n    {\n      \"price\": 0.0726,                          // Current price\n      \"bubble_index\": -29.30591863,             // Bubble index\n      \"google_trend_percent\": 0.0365,           // Google trend percentage\n      \"mining_difficulty\": 181.543,             // Mining difficulty\n      \"transaction_count\": 248,                 // Transaction count\n      \"address_send_count\": 424,                // Address send count\n      \"tweet_count\": 0,                         // Tweet count\n      \"date_string\": \"2010-07-18\"               // Date string\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Tow Year Ma Multiplier

This endpoint provides data for the Tow Year Ma Multiplier

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                              
  "msg": "success",                         
  "data": [
    {
      "timestamp": 1282003200000,               // Timestamp (in milliseconds)
      "price": 0.07,                            // Current price
      "moving_average_730": 0.07,               // 2-year moving average (730 represents the period)
      "moving_average_730_multiplier_5": 0.35000000000000003, // 5 times the 2-year moving average (Multiplier)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/2-year-ma-multiplier": {
      "get": {
        "summary": "Tow Year Ma Multiplier",
        "description": "",
        "operationId": "tow-year-ma-multiplier",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                              \n  \"msg\": \"success\",                         \n  \"data\": [\n    {\n      \"timestamp\": 1282003200000,               // Timestamp (in milliseconds)\n      \"price\": 0.07,                            // Current price\n      \"moving_average_730\": 0.07,               // 2-year moving average (730 represents the period)\n      \"moving_average_730_multiplier_5\": 0.35000000000000003, // 5 times the 2-year moving average (Multiplier)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### 200-Week Moving Avg Heatmap

This endpoint provides data for the 200-Week Moving Avg Heatmap

***Cache / Update Frequency:*** every day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ✅        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                              
  "msg": "success",                         
  "data": [
    {
      "timestamp": 1325203200000,          // Timestamp (in milliseconds)
      "price": 4.31063509000584,           // Current price
      "moving_average_1440": 4.143619070636635, // 200-week moving average (1440 represents the period)
      "moving_average_1440_ip": 0,         // Position of the moving average (IP indicator)
    }
  ]
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/200-week-moving-average-heatmap": {
      "get": {
        "summary": "200-Week Moving Avg Heatmap",
        "description": "",
        "operationId": "tow-hundred-week-moving-avg-heatmap",
        "responses": {
          "200": {
            "description": "200",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{\n  \"code\": \"0\",                              \n  \"msg\": \"success\",                         \n  \"data\": [\n    {\n      \"timestamp\": 1325203200000,          // Timestamp (in milliseconds)\n      \"price\": 4.31063509000584,           // Current price\n      \"moving_average_1440\": 4.143619070636635, // 200-week moving average (1440 represents the period)\n      \"moving_average_1440_ip\": 0,         // Position of the moving average (IP indicator)\n    }\n  ]\n}\n"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          },
          "400": {
            "description": "400",
            "content": {
              "application/json": {
                "examples": {
                  "Result": {
                    "value": "{}"
                  }
                },
                "schema": {
                  "type": "object",
                  "properties": {}
                }
              }
            }
          }
        },
        "deprecated": false
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Altcoin Season Index

This endpoint provides data for the altcoin season index

***Cache / Update Frequency:*** 5 minute for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1491177600000,
      "altcoin_index": 96,
      "altcoin_marketcap": 0
    },
    {
      "timestamp": 1491264000000,
      "altcoin_index": 100,
      "altcoin_marketcap": 0
    },
    {
      "timestamp": 1491350400000,
      "altcoin_index": 96,
      "altcoin_marketcap": 0
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/altcoin-season": {
      "get": {
        "description": "",
        "operationId": "get_apiindexaltcoin-season",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Short Term Holder SOPR

This endpoint provides data for the bitcoin short term holder sopr

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1255305600000,
      "price": 0.00110205,
      "sth_sopr": 45.98748129
    },
    {
      "timestamp": 1255651200000,
      "price": 0.00124491,
      "sth_sopr": 1.24312355
    },
    {
      "timestamp": 1255824000000,
      "price": 0.00122546,
      "sth_sopr": 1.04147332
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-sth-sopr": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-sth-sopr",
        "responses": {
          "200": {
            "description": "",
            "content": {
              "application/json": {
                "examples": {
                  "New Example": {
                    "summary": "New Example",
                    "value": "{\n  \"code\": \"0\",\n  \"data\": [\n    {\n      \"timestamp\": 1255305600000,\n      \"price\": 0.00110205,\n      \"sth_sopr\": 45.98748129\n    },\n    {\n      \"timestamp\": 1255651200000,\n      \"price\": 0.00124491,\n      \"sth_sopr\": 1.24312355\n    },\n    {\n      \"timestamp\": 1255824000000,\n      \"price\": 0.00122546,\n      \"sth_sopr\": 1.04147332\n    },\n}\n"
                  }
                }
              }
            }
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Long Term Holder SOPR

This endpoint provides data for the bitcoin long term holder sopr

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1255305600000,
      "price": 0.00110205,
      "lth_sopr": 45.98748129
    },
    {
      "timestamp": 1255651200000,
      "price": 0.00124491,
      "lth_sopr": 1.24312355
    },
    {
      "timestamp": 1255824000000,
      "price": 0.00122546,
      "lth_sopr": 1.04147332
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-lth-sopr": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-lth-sop",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Short Term Holder Realized Price

This endpoint provides data for the bitcoin short term holder realized price

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1325376000000,
      "price": 4.61211781,
      "sth_realized_price": 4.8958766225
    },
    {
      "timestamp": 1325462400000,
      "price": 5.13201225,
      "sth_realized_price": 4.8806352365
    },
    {
      "timestamp": 1325548800000,
      "price": 5.21773083,
      "sth_realized_price": 4.8736945702
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-sth-realized-price": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-sth-realized-price",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Long Term Holder Realized Price

This endpoint provides data for the bitcoin long term holder realized price

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1325376000000,
      "price": 4.61211781,
      "lth_realized_price": 4.8958766225
    },
    {
      "timestamp": 1325462400000,
      "price": 5.13201225,
      "lth_realized_price": 4.8806352365
    },
    {
      "timestamp": 1325548800000,
      "price": 5.21773083,
      "lth_realized_price": 4.8736945702
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-lth-realized-price": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-lth-realized-price",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Short Term Holder Supply

This endpoint provides data for the bitcoin short term holder supply

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "price": 10.8584714558738,
      "short_term_holder_supply": 3682358,
      "timestamp": 1313625600000
    },
    {
      "price": 11.6704730432496,
      "short_term_holder_supply": 3682497,
      "timestamp": 1313712000000
    },
    {
      "price": 11.4597317393337,
      "short_term_holder_supply": 3680156,
      "timestamp": 1313798400000
    },
    {
      "price": 11.3544813407364,
      "short_term_holder_supply": 3684825,
      "timestamp": 1313884800000
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-short-term-holder-supply": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-short-term-holder-supply",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Long Term Holder Supply

This endpoint provides data for the bitcoin long term holder supply

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "price": 10.8584714558738,
      "long_term_holder_supply": 3395092,
      "timestamp": 1313625600000
    },
    {
      "price": 11.6704730432496,
      "long_term_holder_supply": 3401503,
      "timestamp": 1313712000000
    },
    {
      "price": 11.4597317393337,
      "long_term_holder_supply": 3411444,
      "timestamp": 1313798400000
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-long-term-holder-supply": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-long-term-holder-supply",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin RHODL Ratio

This endpoint provides data for the bitcoin rhodl ratio

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "price": 0.07,
      "rhodl_ratio": 0.19768584894587235,
      "timestamp": 1282003200000
    },
    {
      "price": 0.068,
      "rhodl_ratio": 0.3765371066876411,
      "timestamp": 1282089600000
    },
    {
      "price": 0.0667,
      "rhodl_ratio": 0.55947437296653,
      "timestamp": 1282176000000
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-rhodl-ratio": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-rhodl-ratio",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Reserve Risk

This endpoint provides data for the bitcoin reserve risk

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "price": 0.07,
      "reserve_risk_index": 1.0463483830080946,
      "movcd": 0.0031006755142484214,
      "hodl_bank": 0.06689932448575159,
      "vocd": 0.0031006755142484214,
      "timestamp": 1282003200000
    },
    {
      "price": 0.068,
      "reserve_risk_index": 0.5285777367358181,
      "movcd": 0.006252211158717467,
      "hodl_bank": 0.12864711332703413,
      "vocd": 0.009403746803186513,
      "timestamp": 1282089600000
    },
    {
      "price": 0.0667,
      "reserve_risk_index": 0.3469505118474761,
      "movcd": 0.0031006755142484214,
      "hodl_bank": 0.19224643781278572,
      "vocd": 0.0018287503434234224,
      "timestamp": 1282176000000
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-reserve-risk": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-reserve-risk",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Active Addresses

This endpoint provides data for the bitcoin active addresses

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1282003200000,
      "price": 0.07,
      "active_address_count": 494
    },
    {
      "timestamp": 1282089600000,
      "price": 0.068,
      "active_address_count": 726
    },
    {
      "timestamp": 1282176000000,
      "price": 0.0667,
      "active_address_count": 470
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-active-addresses": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-active-addresses",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin New Addresses

This endpoint provides data for the bitcoin new addresses

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1282003200000,
      "price": 0.07,
      "new_address_count": 331
    },
    {
      "timestamp": 1282089600000,
      "price": 0.068,
      "new_address_count": 415
    },
    {
      "timestamp": 1282176000000,
      "price": 0.0667,
      "new_address_count": 316
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-new-addresses": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-new-addresses",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Net Unrealized PNL

This endpoint provides data for the bitcoin net unrealized profit/loss (nupl)

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "price": 0,
      "net_unpnl": 0,
      "timestamp": 1230940800000
    },
    {
      "price": 0,
      "net_unpnl": 0,
      "timestamp": 1231027200000
    },
    {
      "price": 0,
      "net_unpnl": 0,
      "timestamp": 1231113600000
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-net-unrealized-profit-loss": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-net-unrealized-profit-loss",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Correlations 

This endpoint provides data for the bitcoin correlations (GLD, IWM, QQQ, SPY, TLT)

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1284508800000,
      "price": 0.06080235,
      "gld": -0.5150866328682138,
      "iwm": -0.4464952558926045,
      "qqq": 0,
      "spy": -0.38000905719099726,
      "tlt": 0.32525293786188403
    },
    {
      "timestamp": 1284595200000,
      "price": 0.0805732,
      "gld": -0.1441145695322488,
      "iwm": -0.390257896507018,
      "qqq": 0,
      "spy": -0.3562006006485584,
      "tlt": 0.25421749956089384
    },
    {
      "timestamp": 1284681600000,
      "price": 0.09079794,
      "gld": 0.18856803587350612,
      "iwm": -0.06826869030058404,
      "qqq": 0,
      "spy": -0.03849870412867858,
      "tlt": -0.02643535666282007
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-correlation": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-correlation",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Macro Oscillator (BMO)

This endpoint provides data for the bitcoin macro oscillator (bmo)

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "price": 6.3162949999999976,
      "bmo_value": -0.25927286591542786,
      "timestamp": 1326067200000
    },
    {
      "price": 6.449687599999999,
      "bmo_value": -0.23528273675333555,
      "timestamp": 1326153600000
    },
    {
      "price": 6.899966666666668,
      "bmo_value": -0.17373343317542636,
      "timestamp": 1326240000000
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-macro-oscillator": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-macro-oscillator",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Options/Futures OI Ratio

This endpoint provides data for the options/futures oi ratio

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "btc_option_vs_futures_radio": 45.1,
      "eth_option_vs_futures_radio": 21.92,
      "timestamp": 1592956800000
    },
    {
      "btc_option_vs_futures_radio": 45.15,
      "eth_option_vs_futures_radio": 23.16,
      "timestamp": 1593043200000
    },
    {
      "btc_option_vs_futures_radio": 47.27,
      "eth_option_vs_futures_radio": 23.65,
      "timestamp": 1593129600000
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/option-vs-futures-oi-ratio": {
      "get": {
        "description": "",
        "operationId": "get_apiindexoption-vs-futures-oi-ratio",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin vs Global M2 Supply & Growth

This endpoint provides data for the bitcoin vs global m2 supply & growth

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1369008000000,
      "price": 117.8186364699,
      "global_m2_yoy_growth": 5.5654014717,
      "global_m2_supply": 59166686473105
    },
    {
      "timestamp": 1369612800000,
      "price": 126.392905903,
      "global_m2_yoy_growth": 5.8571414345,
      "global_m2_supply": 59490171457382
    },
    {
      "timestamp": 1370217600000,
      "price": 122.9491879018,
      "global_m2_yoy_growth": 6.7670545757,
      "global_m2_supply": 60072386054198
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-vs-global-m2-growth": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-vs-global-m2-growth",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin vs US M2 Supply & Growth

This endpoint provides data for the bitcoin vs US m2 supply & growth

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1278979200000,
      "price": 0.06183332,
      "us_m2_yoy_growth": 0.1321,
      "us_m2_supply": 8639800000000
    },
    {
      "timestamp": 1279065600000,
      "price": 0.05815725,
      "us_m2_yoy_growth": 0.1321,
      "us_m2_supply": 8639800000000
    },
    {
      "timestamp": 1279152000000,
      "price": 0.05640261,
      "us_m2_yoy_growth": 0.1321,
      "us_m2_supply": 8639800000000
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-vs-us-m2-growth": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-vs-us-m2-growth",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Bitcoin Dominance

This endpoint provides data for the bitcoin dominance

***Cache / Update Frequency:*** 1 day for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "timestamp": 1367366400000,
      "price": 139,
      "bitcoin_dominance": 94.3595,
      "market_cap": 1545031856
    },
    {
      "timestamp": 1367625600000,
      "price": 98.0999984741,
      "bitcoin_dominance": 93.8787,
      "market_cap": 1097883152
    },
    {
      "timestamp": 1367884800000,
      "price": 112.25,
      "bitcoin_dominance": 94.3851,
      "market_cap": 1240126128
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/index/bitcoin-dominance": {
      "get": {
        "description": "",
        "operationId": "get_apiindexbitcoin-dominance",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Exchanges Assets Transparency

This endpoint provides transparency data of exchange assets, including total balances, inflows, balance changes, open interest, leverage, and trading volume.

***Cache / Update Frequency:*** 1 hour

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",                         // Status code
  "data": [
    {
      "exchange_name": "Binance",       //Exchange name
      "exchange_logo_url": "https://cdn.coinglasscdn.com/static/exchanges/270.png",  //Exchange Logo
      "balance_usd": 178382444198.04,   // Total balance
      "balance_change_usd_24h": -4244709940.9,  // 24h change
      "balance_change_usd_7d": 183489103818.63, // 7d change
      "inflow_usd_24h": 1104357008.908988,      // 24h inflow
      "inflow_usd_7d": 870098130.1614555,       // 7d inflow
      "open_interest": 28940016260,             // Open interest
      "average_leverage": 0.1622,               // Avg leverage
      "volume_usd": 114901619432                // Volume
    },
    {
      "exchange_name": "Bitfinex",              //Exchange Name
      "exchange_logo_url": "https://cdn.coinglasscdn.com/static/exchanges/bitfinex.jpg", //Exchange Logo
      "balance_usd": 25836820506.17,            // Total balance
      "balance_change_usd_24h": -164420313.45,  // 24h change
      "balance_change_usd_7d": 26135897993.59,  // 7d change
      "inflow_usd_24h": 225181636.35856062,     // 24h inflow
      "inflow_usd_7d": 706172180.891416,        // 7d inflow
      "open_interest": 732439767,               // Open interest
      "average_leverage": 0.0283,               // Avg leverage
      "volume_usd": 68891576                    // Volume
    }
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/exchange_assets_transparency/list": {
      "get": {
        "description": "",
        "operationId": "get_apiexchange_assets_transparencylist",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": []
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Futures vs Spot Volume Ratio

This endpoint provides time-series data for the futures-to-spot trading volume ratio, including timestamp, volume ratio, futures trading volume (USD), and spot trading volume (USD).

**Cache / Update Frequency:** Real time for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
  {
    "time": 1766588040000,        // timestamp (ms)
    "futures_spot_vol_ratio": 16.9974, // futures / spot volume ratio
    "futures_vol_usd": 59900899.685,   // futures volume (USD)
    "spot_vol_usd": 3524120.4165       // spot volume (USD)
  },
  {
    "time": 1766588100000,        // timestamp (ms)
    "futures_spot_vol_ratio": 9.0887,  // futures / spot volume ratio
    "futures_vol_usd": 24469968.832,   // futures volume (USD)
    "spot_vol_usd": 2692346.1708       // spot volume (USD)
  }
]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/futures_spot_volume_ratio": {
      "get": {
        "description": "",
        "operationId": "get_apifutures_spot_volume_ratio",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "exchange_list",
            "schema": {
              "type": "string",
              "default": "Binance"
            },
            "description": "List of exchange names to retrieve data from (e.g.,  'Binance, OKX, Bybit')",
            "required": true
          },
          {
            "in": "query",
            "name": "symbol",
            "schema": {
              "type": "string",
              "default": "BTC"
            },
            "required": true,
            "description": "Trading coin (e.g., BTC).Retrieve supported coins via the 'support-coins' API."
          },
          {
            "in": "query",
            "name": "interval",
            "schema": {
              "type": "string",
              "default": "1h"
            },
            "required": true,
            "description": "Time interval for data aggregation.Supported values: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 6h, 8h, 12h, 1d, 1w."
          },
          {
            "in": "query",
            "name": "limit",
            "schema": {
              "type": "integer"
            },
            "description": "Number of results per request.Default: 1000, Maximum: 1000."
          },
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer",
              "format": "int64"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Economic Data

This endpoint provides data for the economic data

***Cache / Update Frequency:*** 10 minutes for all the API plans.

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

<br />

**Response Data**

```json
{
  "code": "0",
  "data": [
    {
      "calendar_name": "Seasonally adjusted industrial output (MoM)(May)",
      "country_code": "SK",
      "country_name": "Korea",
      "data_effect": "Minor Impact",
      "forecast_value": "-0.1%",
      "revised_previous_value": "",
      "previous_value": "-0.9%",
      "publish_timestamp": 1751238000000,
      "published_value": "-2.9%",
      "importance_level": 1, //1,2,3
      "has_exact_publish_time": 1
    },
    {
      "calendar_name": "Industrial Output(YoY)(May)",
      "country_code": "SK",
      "country_name": "Korea",
      "data_effect": "Minor Impact",
      "forecast_value": "2.6%",
      "revised_previous_value": "",
      "previous_value": "4.9%",
      "publish_timestamp": 1751238000000,
      "published_value": "0.2%",
      "importance_level": 1,  //1,2,3
      "has_exact_publish_time": 1
    },
}

```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/calendar/economic-data": {
      "get": {
        "description": "",
        "operationId": "get_apicalendareconomic_data",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "name": "start_time",
            "in": "query",
            "required": false,
            "description": "Start timestamp in milliseconds. The maximum supported range is up to 15 days before the current time.",
            "schema": {
              "type": "integer",
              "default": ""
            }
          },
          {
            "name": "end_time",
            "in": "query",
            "required": false,
            "description": "End timestamp in milliseconds. The maximum supported range is up to 15 days after the current time.",
            "schema": {
              "type": "integer",
              "default": ""
            }
          },
          {
            "name": "language",
            "in": "query",
            "required": false,
            "description": "Supported language :  'en' or  'zh'",
            "schema": {
              "type": "string",
              "default": ""
            }
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### News

This endpoint provides an instant news (up to nearly 1000 news items).

***Cache / Update Frequency:*** Real-time updates

***This endpoint is available on the following*** [API plans](https://www.coinglass.com/pricing)：

| Plans     | Hobbyist | Startup | Standard | Professional | Enterprise |
| :-------- | :------- | :------ | :------- | :----------- | :--------- |
| Available | ❌        | ✅       | ✅        | ✅            | ✅          |

##### Response Data

```json
{
  "code": "0",
  "data": [
    {
      "article_picture":  "https://images.cointelegraph.com/images/528_aHR0cHM6Ly9zMy5jb2ludGVsZWdyYXBoLmNvbS91cGxvYWRzLzIwMjUtMDIvMDE5NTNkOTUtOTEyYi03MTE4LWE3NTEtNDRjNDExZWUzNmMy.jpg",  //Article Picture
      "article_title": "Crypto ETFs ‘punching above weight’ as almost half of ETF investers plan buys", // Article Title
      "article_content": "<p>Nearly h \n</blockquote> <!---->",  //Article Content
      "source_name": "COINTELEGRAPH",   // Source Name
      "source_website_logo": "https://cdn.coinglasscdn.com/news/coin_telegraph.png",   //Source Website Logo
      "article_release_time": 1762482358000, //Article Release Time
      "article_description": "<p>Bloomberg ETF analyst Eric Balchunas said it was “shocking” to see Schwab’s findings that crypto ETF investments could be on par with those in bond ETFs.</p>" // Article Description
    },

    {
      "article_picture": "https://images.cointelegraph.com/images/528_aHR0cHM6Ly9zMy5jb2ludGVsZWdyYXBoLmNvbS91cGxvYWRzLzIwMjUtMTEvMDE5YTViM2MtODFkOC03NWFhLTg2MjEtOGEyYmZjMDJhZDk0.jpg",
      "article_title": "Bitcoin at $100K is ‘speed bump’ to $56K, but data signals no signs of panic",
      "article_content": "<p data-ct-non-bby 2030.</p> <!---->",
      "source_name": "COINTELEGRAPH",
      "source_website_logo": "https://cdn.coinglasscdn.com/news/coin_telegraph.png",
      "article_release_time": 1762478945000,
      "article_description": "<p>Bloomberg analyst Mike McGlone says Bitcoin hitting $100,000 is “a speed bump” to $56,000, but other analysts say Bitcoin has bottomed out.</p>"
    },
  ]
}
```

##### OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "coinglass",
    "version": "3.0"
  },
  "servers": [
    {
      "url": "https://open-api-v4.coinglass.com"
    }
  ],
  "components": {
    "securitySchemes": {
      "sec0": {
        "type": "apiKey",
        "in": "header",
        "name": "CG-API-KEY"
      }
    }
  },
  "security": [
    {
      "sec0": []
    }
  ],
  "paths": {
    "/api/article/list": {
      "get": {
        "description": "",
        "operationId": "get_apiarticlelist",
        "responses": {
          "200": {
            "description": ""
          }
        },
        "parameters": [
          {
            "in": "query",
            "name": "start_time",
            "schema": {
              "type": "integer"
            },
            "description": "Start timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "end_time",
            "schema": {
              "type": "integer"
            },
            "description": "End timestamp in milliseconds (e.g., 1641522717000)."
          },
          {
            "in": "query",
            "name": "language",
            "schema": {
              "type": "string"
            },
            "description": "Supported languages: 'en', 'zh', 'zh-tw'"
          },
          {
            "in": "query",
            "name": "page",
            "schema": {
              "type": "integer"
            },
            "description": "Current page number"
          },
          {
            "in": "query",
            "name": "per_page",
            "schema": {
              "type": "integer"
            },
            "description": "Number of items returned per page"
          }
        ]
      }
    }
  },
  "x-readme": {
    "headers": [],
    "explorer-enabled": true,
    "proxy-enabled": true
  },
  "x-readme-fauxas": true
}
```


---


#### Getting Started

###### Base URL

`wss://open-ws.coinglass.com/ws-api`

###### Connection

To connect, use the following URL with your API key:

```
wss://open-ws.coinglass.com/ws-api?cg-api-key={your_api_key}
```

###### Connection Handling

* The system will automatically disconnect if there are network issues.
* To maintain a stable connection, it is recommended to send a `'ping'` message every 20 seconds. Expect a `'pong'` response.

###### Subscription

To subscribe to a channel, send the following message:

```json
{
    "method": "subscribe",
    "channels": ["liquidationOrders"]
}
```

###### Unsubscription

To unsubscribe from a channel, send the following message:

```json
{
    "method": "unsubscribe",
    "channels": ["liquidationOrders"]
}
```

###### Response Example

Upon receiving data, the response will look like this:

```json
{
    "channel": "liquidationOrders",
    "data": [
        {
            "baseAsset": "BTC",
            "exName": "Binance",
            "price": 56738.00,
            "side": 2,
            "symbol": "BTCUSDT",
            "time": 1725416318379,
            "volUsd": 3858.18400
        }
    ]
}
```

***

This format ensures clarity and ease of use when interacting with the WebSocket API.


---


#### Liquidation Order

The liquidation order snapshot streams provide information on forced liquidation orders for market symbols.

<span style={{ color: "red", fontSize: "24px", fontWeight: "bold" }}># Required Account Level: Standard Edition and Above</span>

##### Real-Time Liquidation Orders Push

###### Channel: `liquidationOrders`

To subscribe to the `liquidationOrders` channel, send the following message:

```json
{
    "method": "subscribe",
    "channels": ["liquidationOrders"]
}
```

###### Response Example

Upon receiving data, the response will look like this:

```json
{
    "channel": "liquidationOrders",
    "data": [
        {
            "baseAsset": "BTC",
            "exName": "Binance",
            "price": 56738.00,
            "side": 2, //side=1   Long liquidation     side=2   Short liquidation
            "symbol": "BTCUSDT",
            "time": 1725416318379,
            "volUsd": 3858.18400
        }
    ]
}
```


---


#### Futures Trade Order

The futures trade order streams provide real-time information on executed futures trades for market symbols.

<span style={{ color: "red", fontSize: "24px", fontWeight: "bold" }}># Required Account Level: Standard Edition and Above</span>

```text
##### Real-Time Futures Trade Orders Push

###### Channel: `futures_trades@``{exchange}`_`{symbol}`@``{minVol}`

To subscribe to the `futures_trades` channel, send the following message: 




```

```json
{
    "method": "subscribe",
    "channels": ["futures_trades@Binance_BTCUSDT@10000"]
}
```

###### Response Example

Upon receiving data, the response will look like this:

```json
{
    "channel": "futures_trades@Binance_BTCUSDT@10000",
    "data": [
        {
            "baseAsset": "BTC",
            "exName": "Binance",
            "price": 56738.00,
            "side": 2,//side=1  sell.   side=2   buy   
            "symbol": "BTCUSDT",
            "time": 1725416318379,
            "volUsd": 3858.18400
        }
    ]
}
```

<br />

###### Response Example

Upon receiving data, the response will look like this:


---


#### Version 3.0

Old Version 3.0 : [https://docs.coinglass.com/v3.0/reference/coins#/](https://docs.coinglass.com/v3.0/reference/coins#/)


---

