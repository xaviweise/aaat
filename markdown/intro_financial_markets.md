(intro_financial_markets)=
# Financial Markets

## Introduction

Financial markets address a fundamental challenge faced by societies: the efficient allocation of savings toward productive uses. Individuals and institutions with excess funds aim to achieve the highest returns from them (that is, to invest) while keeping them as readily available as possible (i.e. with maximum *liquidity*, a central concept in modern finance that will be discussed formally in {ref}`liquidity_modelling`). Consequently, they often prefer to lend money on a short-term basis. Conversely, those requiring capital (for example, to launch new ventures, expand existing businesses, acquire assets such as homes through mortgages, or fund social programs) seek to secure funds at minimal cost and for extended periods. Without a mechanism to reconcile these opposing objectives, surplus funds may remain idle, hindering their potential to contribute to economic productivity.

Modern economies solve this problem in two complementary ways, which form the backbone of the financial system: the banking system and financial markets {cite:p}`Mehrling2011NewLombardStreet`. This chapter explains how each of these two mechanisms resolves the tension between short-term liquidity and long-term funding, with a strong focus on financial markets, which will be the backbone of the rest of the book. It then introduces the main asset classes traded in these markets, before turning to how markets are structured (the venues, participants, and protocols through which trading actually happens) and how that structure is regulated. Later chapters build directly on this material: {ref}`intro_financial_instruments` develops the mechanics and valuation of the instruments introduced here, and {ref}`market_microstructure` delves deeper into the trading mechanisms briefly introduced in this chapter.

## The Banking System

In the banking system, the main protagonist is, of course, the bank: an institution that offers short-term deposits with high availability to those with excess funds, and long-term loans to those who need funds. This practice is known as *maturity transformation*. To meet potential withdrawals, the bank keeps a *liquidity buffer*: a part of its assets held in cash and short-term financial instruments that can be sold quickly. The buffer should not be confused with the bank's *capital*, which is the part of its funding provided by shareholders and whose role is to absorb losses. Mehrling's *money view* of banking frames this as banks acting as dealers in liquidity, i.e. players that intermediate between depositors who want to lend short and borrowers who want to borrow long {cite:p}`Mehrling2011NewLombardStreet`. This activity is, however, not exempt from risk:

-   **liquidity risk**: the demand to withdraw deposits may exceed the liquidity buffer, so that depositors cannot be paid on time. The extreme case is a *bank run*, which mature banking systems mitigate with deposit insurance and with central banks acting as lenders of last resort

-   **credit risk**: borrowers may default on their obligations and fail to return the funds. These losses are absorbed first by the bank's capital

-   **interest rate risk**: loans often pay a fixed rate for years, while the cost of deposits can rise quickly. When rates go up, the bank's margin narrows and the market value of its long-term assets falls

The three risks reinforce each other. Silicon Valley Bank failed in March 2023 after rising interest rates had reduced the value of its long-term bonds. It sold part of them at a loss, and that news triggered a run by depositors who were mostly uninsured and closely connected to each other {cite:p}`FedSVB2023`.

A simple model shows why runs are so hard to insure against with a buffer alone. Suppose that a bank has many equal depositors and that each one withdraws their money over the next month with probability $p$. If they decide independently, the law of large numbers works in favour of the bank: the withdrawn fraction $W$ will be very close to $p$, and a buffer slightly above $p$ is enough. Depositors, however, read the same news. We can represent this with a common shock $Z \sim \mathcal N(0,1)$ that moves all of them in the same direction, with correlation $\rho$. For a large number of depositors, the probability that withdrawals exceed a buffer $b$ (measured as a fraction of deposits) is

$$P(W > b) = \Phi\left(\frac{\Phi^{-1}(p)-\sqrt{1-\rho}\,\Phi^{-1}(b)}{\sqrt{\rho}}\right),$$

where $\Phi$ is the standard normal cumulative distribution function. This is the same one-factor model that is widely used for losses in loan portfolios {cite:p}`Vasicek2002LoanPortfolio`, applied here to deposits. {numref}`fig:fm_liquidity_buffer` shows the result for $p = 5\%$. With independent depositors, a buffer of 5.5% keeps the probability of a shortfall at 1%. With a correlation of $\rho = 0.2$, the same level of safety requires a buffer of 25%, although each individual depositor is exactly as likely to withdraw as before. Holding such a buffer would defeat the purpose of the bank, which is to lend. This is why deposit insurance and the lender of last resort matter: they act on the correlation, by removing the reason to run when others do. The derivation and the simulation are in the [Financial Markets notebook](../notebooks/financial_markets.ipynb).

```{figure} figures/fm_liquidity_buffer.png
---
width: 85%
name: fig:fm_liquidity_buffer
---
Probability that withdrawals over one month exceed the liquidity buffer of a bank, when each depositor withdraws with probability $p = 5\%$. The dots mark the buffer needed to keep that probability at 1%.
```

Banks are compensated for these risks by the difference between the interest they charge on loans and the interest they pay on deposits, which also has to cover their operating costs. The banking system has traditionally been the core of the financial system in Europe, in contrast to the USA, where financial markets play a larger role.

## Financial Markets

In financial markets, those who need funds issue financial instruments: legally binding contracts that articulate the terms under which funds will be returned (or not) to the investor, including a potential compensation for the service. So far, though, that is little different from a traditional banking loan. What sets financial instruments apart is the possibility of transferring ownership of the contract, i.e. the right to receive those future cash flows. This gives the investor a way to recover funds before the contract ends, solving the liquidity problem even if the underlying contract has a long-term horizon. {numref}`fig:fm_banks_vs_markets` compares both mechanisms.

```{figure} figures/fm_banks_vs_markets.png
---
width: 90%
name: fig:fm_banks_vs_markets
---
Two ways to connect savers and borrowers. A bank holds both contracts on its own balance sheet. In a market, savers hold the contract of the borrower directly and recover their funds by selling it to another investor.
```

However, doing so requires the investor to find a counterpart willing to purchase the instrument, and to agree on a price. But pricing financial instruments is not a simple task, since their value depends on assumptions about the certainty of those future cash flows (for instance, what if the borrower is unable to pay back in the future?). There are also opportunity costs to consider, as a potential investor will compare the expected return on the instrument with other productive uses of their money before committing to the transaction. Financial markets developed precisely to solve these two problems: finding counterparts, and setting a price.

Financial markets are the place where interested parties meet and negotiate prices. In *primary markets*, financial instruments are issued by borrowers and acquired initially by investors, sometimes via intermediaries like banks. In *secondary markets*, already-issued instruments are traded between investors, with the original borrower no longer playing any part in the process. Most trading today occurs in secondary markets, which typically focus the attention of investors, financial journalists, regulators, and policy makers, among others.

This is because financial markets, and particularly secondary markets, serve two functions at once: they give investors a mechanism to obtain liquidity from their investments, and they enable price discovery. As in any market, the price of a financial instrument is whatever two willing parties agree to transact at, independently of the subjective value each of them places on it. By bringing many investors together in the same venue to negotiate, financial markets aggregate their diverse expectations about the value of an instrument into a single price. That price then guides other investors' future decisions, and serves as a reference to settle contracts (e.g. in derivatives); value the instruments held by companies; and provide metrics for the health of specific companies or the broad economy. 

## Who Participates in Financial Markets?

Financial markets primarily involve legal entities, although natural persons (individuals) may also participate, typically through intermediaries such as banks or brokers. On the issuing side, corporations issue securities to fund their business activities, while governments at all levels (local, regional, national, and supranational) issue bonds to finance social programs or public investments. Banks also design and issue customized products aimed at meeting the investment needs of institutional and individual investors.

On the demand side, institutional investors such as hedge funds, mutual funds, pension funds, and insurance companies acquire financial instruments either to generate returns for their clients or to manage specific risks. Corporations also buy financial instruments, both to make their excess cash productive and to hedge against business risks. Banks acquire these instruments as part of their liquidity management, to generate returns on customer deposits, and to mitigate financial risks. Central banks are participants as well, using financial instruments to execute monetary policy and influence money supply and interest rates.

In terms of intermediation, banks and brokers facilitate market transactions. Banks, particularly in their role as market-makers, are key *liquidity providers*: they stand ready to buy or sell financial instruments, profiting from the spread (the difference between the buying and selling price), which compensates them for holding the instrument until a counterparty emerges that is willing to take the other side of the trade. Brokers, by contrast, connect buyers and sellers through their networks or proprietary platforms, charging a fee for matchmaking without holding the instruments themselves.

A more recent addition to this landscape is the category of *new liquidity providers*: technology-driven non-bank firms, many of which originated in high-frequency trading, that use automated algorithms to provide liquidity in electronic markets. They compete directly with traditional bank market-makers on speed and pricing.

## Types of Financial Instruments and Asset Classes

Financial instruments are the building blocks of financial markets: the contracts or securities through which money flows. They are typically grouped into distinct *asset classes* based on their characteristics, the type of return they provide, and the markets they trade in. This section introduces each asset class only at the level needed to understand market structure and regulation; {ref}`intro_financial_instruments` covers their economic function, valuation, and risk factors in depth.

The major asset classes are equity, fixed income, money markets, derivatives, foreign exchange (FX), commodities, and cryptocurrencies.

### Equity and Fixed Income

The most well-known financial instruments are stocks and bonds, which form the foundation of two major asset classes: equity and fixed income.

- **Stocks** represent ownership in a corporation and give investors a claim on a portion of the company's assets and earnings. Stocks are part of the equity asset class, providing potential for capital appreciation and dividends. However, they also expose investors to market volatility and business risk, making them a relatively high-risk, high-reward investment.
  
- **Bonds**, on the other hand, are debt securities issued by governments, corporations, or other entities to raise capital. Investors in bonds lend money to the issuer in exchange for periodic interest payments and the return of the bond's face value at maturity. Bonds belong to the fixed income asset class, which generally offers more stable and predictable returns than equity, although they are also subject to risks such as interest rate fluctuations and credit default. Within fixed income, we typically distinguish between rates and credit instruments:
    * **Rates instruments**, whose value is primarily driven by changes in interest rates (e.g. government bond yields, central bank policy rates). Government bonds themselves fall into this category.
    * **Credit instruments**, primarily driven by the creditworthiness of the issuer: corporate bonds being the main example. As we discuss in {ref}`intro_financial_instruments`, corporate bond prices are also influenced by interest rates, and for highly rated issuers with long maturities the rates component often explains most of the daily price changes. The credit component dominates as the credit quality of the issuer falls.

Both stocks and bonds are often referred to as *cash instruments*, meaning their value is set directly by supply and demand for the instrument itself, rather than derived from the price of another instrument.

### Money Markets

Within the fixed income category, the money market is a sub-sector of short-term debt securities that typically mature in less than a year, such as Treasury bills, commercial paper, and certificates of deposit. The European MiFID II regulation lists money-market instruments as their own category, distinct from transferable securities such as bonds {cite:p}`MiFIDII2014`. In practice, this book treats them as part of the broader fixed income family, since they share the same rates-driven valuation logic, just at very short maturities. Money market instruments are highly liquid and relatively low-risk, making them attractive both for institutions managing short-term liquidity needs and for investors seeking a safe place to park cash temporarily.

### Derivatives

Derivatives are financial contracts whose value is derived from the performance of an underlying asset, index, or rate. Equities, bonds, commodities, currencies, and interest rates are all common underlyings. This is why, in some references, derivatives are categorized within the asset class of their underlying instrument, though they are more often treated as an asset class of their own, given how different their risk and valuation properties are from the underlying itself.

The main types differ in the obligation they create: **forwards** and **futures** commit both parties to transact at a fixed price on a future date (forwards are bilateral OTC agreements; futures are their standardized, exchange-traded counterpart); **options** give the buyer the right, but not the obligation, to transact at a fixed price in exchange for an upfront premium; and **swaps** exchange a stream of cash flows between two parties, most commonly a fixed rate for a floating one. By notional outstanding, interest rate derivatives dominate the market, accounting for roughly 80% of the \$700 trillion in global OTC derivatives notional outstanding at the end of 2024 {cite:p}`ISDA2025OTCDerivatives`. {ref}`intro_financial_instruments` develops the payoff structure and valuation of each type in detail.

### Foreign Exchange (FX)

The foreign exchange (FX) market is where participants trade currencies. Transactions in the FX market are generally categorized as either **spot** or **derivative** transactions.

- **Spot transactions** involve the immediate exchange of currencies, typically settling within two business days. They are essential for international trade and finance, but they are not rigorously classified as financial instruments in regulations like MiFID II, since they do not involve contractual obligations extending beyond the settlement period {cite:p}`MiFIDII2014`.

- **FX derivatives**, such as forwards, options, and swaps, are used to hedge currency risk or speculate on currency movements. Unlike spot transactions, these contracts involve specific obligations between parties and therefore are considered financial instruments.

FX markets are used by a wide range of participants, including central banks (to manage currency reserves), corporations (to hedge currency risk in international operations), and investors looking to profit from currency fluctuations.

### Commodities

Commodities are physical goods, grouped broadly into energy (crude oil, natural gas), metals (gold, copper), and agricultural products (wheat, coffee), and priced against benchmarks such as WTI and Brent crude or the London Metal Exchange's base metals contracts. The physical goods themselves are not financial instruments, since they represent tangible assets rather than financial claims. Derivatives on commodities, by contrast, are: futures and options trade on exchanges such as CME and ICE, and the large majority are closed out or cash-settled before expiry rather than resulting in physical delivery, letting investors gain commodity price exposure without having to store or transport the underlying good. Because these contracts can also attract speculative positioning at a scale that affects the physical market, US regulation under Dodd-Frank imposes position limits on commodity derivatives held by non-hedging participants {cite:p}`DoddFrank2010`.

### Cryptocurrencies

Cryptocurrencies, such as Bitcoin and Ether, are a comparatively young asset class built on blockchain technology, a distributed ledger that records and verifies transactions without a central intermediary. Unlike equities or bonds, a cryptocurrency confers no legal claim on an issuer and generates no cash flows, so its price is set entirely by supply and demand for the token itself, which is one reason they are markedly more volatile than traditional asset classes. Stablecoins are a notable exception: tokens designed to track the value of a fiat currency, typically the US dollar, which is why their issuance is the specific target of the US GENIUS Act discussed later in this chapter {cite:p}`GENIUSAct2025`.

Cryptocurrencies themselves are not classified as financial instruments under MiFID II; in the European Union, they instead fall under the dedicated Markets in Crypto-Assets Regulation (MiCA) {cite:p}`MiCA2023`. Derivatives on cryptocurrencies, such as Bitcoin futures listed on CME, are financial contracts in the usual sense, and allow market participants to speculate on or hedge against cryptocurrency price movements just as they would with any other underlying.

## Financial Market Structures

Market structures shape how participants interact and how trades are executed. Traditionally, markets were organized around a network of intermediaries (brokers or dealers who would trade with each other on behalf of their clients or on their own account to provide liquidity), but technology, competition, and regulation have reshaped this considerably. Financial markets can broadly be organized into three structures, based on who is allowed to interact with whom:

**Inter-Dealer Markets**: venues where the role of intermediaries is still central, since they trade exclusively with each other to manage the inventories that result from serving clients in dealer-to-client markets. The main example today is inter-dealer broker networks. Exchanges also started this way, as clubs whose members were the only ones allowed to trade, but most of them have since opened up. Institutional investors can now send their orders to an exchange through the infrastructure of a member, an arrangement known as **Direct Market Access (DMA)**.

**Dealer-to-Client Markets**: the most common venues, where dealers interact with institutional and retail clients. These markets are typically *quote-driven*: dealers set the prices, and clients choose whether to trade at them. This contrasts with *order-driven* markets, such as most exchanges, where the orders of buyers and sellers are matched directly. Chapter {ref}`market_microstructure` develops this distinction and the trading mechanisms behind it. Electronic platforms have increasingly displaced voice-based trading in both cases.

**Alternative ("all-to-all") Markets**: market structures that eliminate the segmentation between dealers and clients, letting any participant (dealer or client) trade under the same conditions. These have gained ground as technology has lowered the cost of running an order book, and as regulation has pushed toward broader competition, most notably Reg NMS in the United States {cite:p}`SEC2005RegNMS` and MiFID I in Europe {cite:p}`MIFID2004`. {numref}`fig:fm_market_structures` summarizes the three structures.

```{figure} figures/fm_market_structures.png
---
width: 95%
name: fig:fm_market_structures
---
The three market structures, according to who can trade with whom. Each line joins two participants who can trade with each other. D stands for dealer and C for client.
```

Markets have historically moved through these three structures in roughly this order: 
* single-dealer platforms, where a client could only trade with one intermediary, common in the early stages of a market or for niche, complex products
* multi-dealer platforms, where competition among dealers improved price transparency for clients
* a dealer-to-dealer layer, letting dealers manage inventory in bulk once trading between them was itself well established
* and finally all-to-all markets, removing the dealer/client distinction altogether. 

No asset class has completed this progression uniformly: as the per-asset-class discussion later in this chapter shows, equities and standardized derivatives are largely all-to-all today, while much of fixed income remains dealer-centric.

As a final note, it is worth mentioning three trends that have driven this evolution across asset classes: **accessibility**, as all-to-all markets let participants reach liquidity directly, bypassing intermediaries; **transparency**, as post-crisis regulation increasingly requires disclosure of pricing and trade data; and **fragmentation**, as more venues competing for the same order flow split liquidity that used to sit on a single exchange {cite:p}`Johnson2010`.

### Market Structure Terminology by Jurisdiction

Regulators on each side of the Atlantic use different terms for broadly the same structures, which can generate some confusion. In the **United States**, regulation distinguishes Exchanges from Alternative Trading Systems (ATS), the latter grouping all non-exchange venues such as ECNs, inter-dealer broker networks, and dark pools. Additionally, Dodd-Frank introduces Swap Execution Facilities (SEFs) as the venue type for standardized derivatives, particularly swaps {cite:p}`DoddFrank2010`.

In **Europe**, MiFID II defines four categories {cite:p}`MiFIDII2014`:
* **Regulated Markets (RMs)**: broadly equivalent to exchanges.
* **Multilateral Trading Facilities (MTFs)**: broadly equivalent to ATS, covering ECNs and dark pools.
* **Organized Trading Facilities (OTFs)**: restricted to non-equity instruments. Unlike an RM or an MTF, whose rules leave no discretion, the operator of an OTF can exercise discretion over how orders are matched. This suits voice and hybrid broking.
* **Systematic Internalizers (SIs)**: not a market structure in the same sense as the others, since an SI is a broker or dealer executing client orders on its own account, outside RMs, MTFs, or OTFs.

## The Building Blocks of Financial Market Structure

### Exchanges

Exchanges are among the oldest institutions in financial markets: centralized venues where buyers and sellers meet to trade. Historically, they were physical floors where traders negotiated prices through open outcry; today they operate almost entirely as electronic **Central Limit Order Books (CLOBs)**, which match buy and sell orders by price and time priority.

An exchange's primary role is price discovery: by aggregating the supply and demand of many participants and publicly disseminating orders and executed trades, it produces a transparent benchmark price and reduces information asymmetry among participants. Its second role is concentrating liquidity, i.e. bringing enough buyers and sellers into one venue that participants can trade without a lengthy search for a counterparty.

Access to exchanges has traditionally been restricted to members such as brokers and dealers, trading on behalf of clients or for their own account. Direct Market Access (DMA), introduced above, now lets institutional investors connect directly through broker-provided infrastructure, reducing reliance on intermediaries.

Prominent examples include the New York Stock Exchange (NYSE) and NASDAQ for US equities, the London Stock Exchange (LSE) and Deutsche Börse in Europe, and the Chicago Mercantile Exchange (CME) and Eurex for standardized derivatives. Many have since diversified into newer instruments such as exchange-traded funds (ETFs). Exchanges increasingly compete with the alternative trading systems discussed next (dark pools and ECNs). This is a competition that regulations in Europe (MiFID) and in the United States (Reg NMS) have actively encouraged by lowering the barriers to running a rival venue {cite:p}`MIFID2004` {cite:p}`SEC2005RegNMS`.

### Inter-Dealer Broker Networks (IDBs)

Inter-dealer broker (IDB) networks act as intermediaries between dealers, particularly in over-the-counter (OTC) markets where trading is less centralized and instruments are often bespoke. Unlike exchanges, IDBs operate exclusively among dealers (e.g. banks and other institutions acting as market makers) helping them manage inventory imbalances, hedge positions, and execute large trades without disrupting the broader market.

IDBs historically relied on voice brokers connecting dealers by phone, well suited to illiquid or bespoke instruments that require negotiation. Electronic platforms have increasingly taken over for more liquid instruments, for example BrokerTec and MTS Cash for government and corporate bonds, ICAP (now part of TP ICAP) for swaps, and EBS for FX. A defining feature of IDBs is anonymity: brokers act as neutral intermediaries so that a dealer's trading strategy or inventory position is not revealed to competitors, which matters most where large trades can move prices.

MiFID II and Dodd-Frank have both pushed IDBs toward greater transparency and reporting {cite:p}`MiFIDII2014` {cite:p}`DoddFrank2010`, and some IDBs now offer institutional investors limited DMA-style access, blurring the line with dealer-to-client markets.

### Electronic Communication Networks (ECNs)

Electronic Communication Networks (ECNs) connect buyers and sellers directly through fully transparent, "lit" order books, much like an exchange. As trading has become almost entirely electronic, the practical differences between ECNs and exchanges have narrowed to two: exchanges retain a dominant role for intermediaries such as market-makers, and exchange prices remain the official reference used for end-of-day valuation and contract settlement.

ECNs matter most where no traditional exchange exists. In FX, platforms such as EBS and Cboe FX (formerly Hotspot) fill that role; in crypto, exchanges such as Binance and Coinbase function as order-driven venues much like ECNs adapted to digital assets. ECNs have also expanded into asset classes that already have exchanges, competing on fees and functionality. Examples are Turquoise in pan-European equities, and BrokerTec and MarketAxess in fixed income, the latter combining ECN-style order books with Request-for-Quote (RfQ) protocols. The most successful ones can end up becoming exchanges themselves: BATS started as an ECN in US equities, registered as an exchange, and is now part of Cboe.

ECNs are subject to the same transparency requirements under MiFID II and Reg NMS as exchanges {cite:p}`MiFIDII2014` {cite:p}`SEC2005RegNMS`, and the proliferation of competing ECNs is itself a driver of the liquidity fragmentation mentioned previously in this chapter.

### Dark Pools

Dark pools are private venues where buy and sell orders are matched without being publicly displayed before execution. Institutional investors use them to execute large orders without signaling their intentions to the broader lit market, which would otherwise move the price against them.

Dark pools use one of three matching mechanisms: **dark order books**, matching hidden limit orders by price and time priority; **midpoint matching**, using the bid-ask midpoint from a lit market as the reference price; and **pass-through mechanisms**, routing unmatched orders to lit venues. A prominent example is Liquidnet in equities.

Because dark trading removes volume from public order books, regulators worry that it can degrade price discovery in lit markets. In the European Union, MiFID II responded with a double volume cap on dark trading in equities, alongside exemptions for large-in-scale orders {cite:p}`MiFIDII2014`. Since October 2025 it has been replaced by a simpler single cap: when dark trading under the reference price waiver exceeds 7% of the total EU volume of an instrument over twelve months, venues must suspend it for three months {cite:p}`ESMA2025VolumeCap`.

### Systematic Internalizers and Wholesalers

A Systematic Internalizer (SI) is an investment firm that executes client orders against its own capital rather than routing them to an exchange, MTF, or OTF. Unlike the venues above, an SI has no central order book open to multiple participants: it quotes bilaterally to its own clients. The term is specific to European regulation. The closest equivalent in US equities is the *wholesaler*, a market maker that executes off-exchange the orders that retail brokers send to it.

SIs traditionally handled smaller or less liquid trades, where a dealer's own capital could offer tighter pricing than an external venue. Over the last decade, the *new liquidity providers* introduced earlier in this chapter (non-bank, technology-driven firms such as Citadel Securities and Virtu Financial, most with roots in high-frequency trading) have become major players in this business on both sides of the Atlantic. In the United States, their main activity as wholesalers is internalizing the retail order flow routed by brokers such as Robinhood: retail orders are relatively uninformed, so they can be matched internally at a saving in fees and spread that is partly passed back to the broker. This arrangement, known as **payment for order flow (PFOF)**, lets brokers offer commission-free trading to retail clients, at the cost of routing that order flow away from lit venues. The mechanism, though, creates a potential conflict of interest, since a broker may prefer the wholesaler that pays more to the one that offers the best price to the client. The two jurisdictions have drawn different conclusions. PFOF remains legal in the United States, subject to disclosure and best-execution duties. The European Union prohibited it in 2024, and the last national exemptions expired on 30 June 2026 {cite:p}`MiFIRReview2024`.

## Market Structure by Asset Class

The three structures and five venue types described above combine differently across asset classes, largely as a function of how standardized the instruments are and how each market's history shaped the balance between dealers and exchanges. The table below summarizes the main pattern. The discussion that follows highlights only what is specific to each asset class.

| Asset class | Dominant venue type | OTC vs. exchange-traded | 
|---|---|---|
| Equity | Exchange / CLOB, with heavy retail internalization in the US | Predominantly exchange-traded |
| Fixed income | Inter-dealer CLOB for government bonds; dealer-to-client RfQ for corporate bonds | Predominantly OTC | 
| FX | Single- and multi-dealer platforms, ECNs | Almost entirely OTC (FX futures are listed) |
| Derivatives | Exchange/CLOB for standardized futures and options; OTC for swaps | Split by standardization | 
| Crypto | Centralized exchanges (CEXs); decentralized exchanges (DEXs) | Spot mostly outside regulated exchanges; futures and ETFs listed on them | 

**Equity** markets are the closest of any asset class to a fully all-to-all structure: the exchanges described above compete with alternative lit venues (e.g. Turquoise) and dark pools (e.g. Liquidnet), all operating under Reg NMS in the US and under MiFID II's transparency rules and dark-trading cap in Europe {cite:p}`SEC2005RegNMS` {cite:p}`MiFIDII2014`. One of the most remarkable features of US equities today is the scale of retail internalization: as mentioned previously, platforms like Robinhood route most retail orders to wholesalers such as Citadel Securities under PFOF arrangements.

**Fixed income** remains the most dealer-centric of the major asset classes, since a dealer's own balance sheet is often needed to take the other side of a trade in less liquid fixed income instruments {cite:p}`Fabozzi2007Handbook`. Government bonds, though, given their relatively high liquidity for this asset class, trade actively on inter-dealer CLOBs (BrokerTec, MTS). Corporate bonds, in contrast, trade mostly dealer-to-client via RfQ on platforms like Tradeweb and MarketAxess. In the United States, electronic trading accounted in 2024 for almost 60% of the volume in Treasuries, almost half in investment-grade corporate bonds, and about a third in high-yield bonds {cite:p}`SIFMA2025FIMarketStructure`, a ranking that follows exactly this liquidity difference. MarketAxess's *Open Trading* model, which lets any participant act as a liquidity provider rather than only traditional dealers, is a notable move toward the all-to-all end of the spectrum.

**FX** is the largest and most liquid market in the world, with an average turnover of \$9.6 trillion per day in April 2025 {cite:p}`BIS2025TriennialFX`. It has no central exchange. Except for listed futures, trading is OTC, across single-dealer platforms (Citi Velocity, Deutsche Bank Autobahn), multi-dealer platforms (LSEG FXall, 360T), and ECNs (EBS, Cboe FX). About 59% of the volume is executed electronically, and dealers match most of their client flow internally instead of passing it on to the inter-dealer market {cite:p}`BIS2025FXExecution`. Non-bank liquidity providers such as Citadel Securities and XTX Markets compete with them for that flow. This structure enables 24-hour trading across time zones, but also means FX liquidity is less uniform than in equities: retail traders face wider spreads, and the practice of *last look* (where a liquidity provider can reject a trade even after quoting a price) remains a live source of regulatory concern about execution quality.

**Derivatives** split cleanly along the degree of standardization of the contract. Futures and many options trade on exchanges (CME, Eurex, ICE) using the same CLOB mechanism as equities. Swaps and other bespoke contracts trade OTC, with platforms like Tradeweb adding electronic trading, and clearing houses like LCH adding central clearing, to what was historically a voice-negotiated market. Instruments such as credit default swaps (CDS) are being increasingly cleared through central counterparties like ICE Clear Credit {cite:p}`DoddFrank2010`. This split is itself a direct consequence of post-2008 regulation, which pushed standardizable OTC contracts toward exchange-like execution and central clearing specifically to reduce the counterparty risk that materialized in that crisis.

**Crypto** does not map cleanly onto the exchange/IDB/ECN/dark-pool/SI taxonomy above, since it grew up outside traditional financial regulation. Centralized exchanges (Binance, Coinbase, Kraken) function much like equity exchanges (with order books), but they also hold the assets of their clients, a function that traditional markets separate from the exchange. For most of their history they have done so without the regulatory oversight, clearing infrastructure, or capital requirements that a traditional exchange carries. Decentralized exchanges (Uniswap, SushiSwap) remove the intermediary altogether: smart contracts and automated market-making (AMM) pools set prices algorithmically from the ratio of assets deposited by liquidity providers, at the cost of lower liquidity and higher fees during network congestion. Beyond spot trading, Decentralized Finance (DeFi) protocols built on the same infrastructure extend to lending, borrowing, and yield farming, while OTC desks (such as Cumberland DRW) serve large institutional trades much as fixed-income dealer desks do. The entry of institutions such as BlackRock and Fidelity into custody and regulated trading venues is steadily narrowing the gap with traditional market structure. This gap has had serious consequences: the absence of the compliance infrastructure taken for granted elsewhere in this chapter is what let the FTX exchange misappropriate customer funds to prop up its affiliated trading firm, Alameda Research, before its 2022 collapse {cite:p}`SEC2022FTXCharges`. The EU's MiCA regulation is the first comprehensive attempt at closing that gap {cite:p}`MiCA2023`.

## Regulation of Financial Markets

Financial market regulation governs the activities of trading venues, intermediaries, and participants, shaping how capital flows and risks are managed. It maps directly onto the risks introduced earlier in this chapter (liquidity risk, credit risk, and, additionally at a market scale, systemic risk) and evolves constantly in response to technological change, market innovation, and crises that expose vulnerabilities in the system. Its main objectives are:

* **Market integrity**: preventing fraud, manipulation, and insider trading.
* **Investor protection**: rules on disclosure, risk assessment, and the fiduciary duties of intermediaries.
* **Transparency**: pre- and post-trade reporting requirements.
* **Systemic risk mitigation**: capital adequacy, margin requirements, and stress testing.
* **Competition**: enabling new entrants and alternative venues while curbing anti-competitive behavior.

### Key Regulatory Frameworks

In the **United States**, two frameworks dominate. **Regulation NMS (Reg NMS)**, introduced in 2005, governs equities. Its best-known provision, the Order Protection Rule (Rule 611), prevented a venue from executing an order at a price worse than the best quote displayed by another one {cite:p}`SEC2005RegNMS`. Since every venue with the best price had to be reached, new venues could attract orders simply by improving the quote, and the rule is frequently cited as a direct source of the market fragmentation discussed throughout this chapter. In December 2026 the SEC voted to rescind it, with effect in 2027 {cite:p}`SEC2026Rule611`. Brokers are still bound by their duty of best execution, but they will have more freedom to choose where to route an order. The **Dodd-Frank Wall Street Reform and Consumer Protection Act**, enacted after the 2008 financial crisis, targets derivatives markets: it introduced Swap Execution Facilities and mandatory central clearing, and imposed stricter oversight on complex financial products {cite:p}`DoddFrank2010`.

In **Europe**, the original **Markets in Financial Instruments Directive (MiFID I)** {cite:p}`MIFID2004`, adopted in 2004, is the direct counterpart to Reg NMS: it abolished the rule requiring EU member states to concentrate trading in a single national exchange, opening the door for Multilateral Trading Facilities such as Chi-X Europe and Turquoise to compete with incumbent exchanges for the same order flow. As with Reg NMS, the result was a larger fragmentation of liquidity. **MiFID II**, adopted in 2014 and applicable since January 2018, replaced it. It preserved that competitive structure but layered a much broader regime on top: harmonized pre- and post-trade transparency requirements across asset classes, the RM/MTF/OTF/SI venue taxonomy introduced earlier in this chapter, a volume cap on dark trading, a best-execution obligation requiring firms to take "all sufficient steps" to obtain the best result for clients, and organizational and risk-control requirements for firms trading via algorithms ({ref}`algorithmic_trading` covers this last piece in full). It is also known for requiring asset managers to pay for investment research separately from trading commissions, a provision that reshaped how sell-side research is funded {cite:p}`MiFIDII2014`. The EU has since reversed course: the Listing Act of 2024 allows firms to pay for research and execution jointly again, with national rules applicable from June 2026 {cite:p}`ListingAct2024`. The **European Market Infrastructure Regulation (EMIR)** complements it specifically for derivatives, mandating central clearing for standardized contracts and enhanced reporting {cite:p}`EMIR2012`.

At a **global** level, the **Basel III** framework sets international banking capital, leverage, and liquidity standards {cite:p}`BCBS2010BaselIII`, and the **International Organization of Securities Commissions (IOSCO)** sets non-binding global benchmarks for securities regulation to support cross-border coordination {cite:p}`IOSCO2017Objectives`.

### Challenges and Recent Developments

Regulating financial markets is a moving target: technological change tends to outpace the frameworks meant to govern it, and cross-border trading creates room for regulatory arbitrage between jurisdictions with different rules. Two developments are closest to this book's own focus on trading and market structure, and merit the most attention here:

* **Algorithmic trading**. Electronic and algorithmic trading were among the first technological shifts to prompt dedicated regulation. MiFID II addresses it directly through RTS 6, which imposes organizational and risk-control requirements on firms trading via algorithms, with specific provisions for high-frequency trading {cite:p}`MiFIDII2014`; {ref}`algorithmic_trading` develops this regulatory framework in full, alongside the technology it governs. The use of large language models and agentic frameworks in trading is likely to be the next area regulators turn to.

* **Cryptocurrencies and digital assets**. As the discussion of crypto market structure earlier in this chapter noted, these markets grew up outside the custody rules, capital requirements, and clearing infrastructure taken for granted elsewhere in this chapter, and that gap keeps producing headline failures. Beyond the 2022 collapses of Terra/Luna, Celsius, and FTX, the February 2025 hack of the Bybit exchange (roughly \$1.5 billion in Ether stolen from a cold wallet, the largest crypto theft on record, which the FBI attributed to North Korea {cite:p}`FBI2025BybitPSA`) shows the exposure is as much about custody and security as about fraud. Regulatory responses remain fragmented across jurisdictions: the EU's MiCA became fully applicable at the end of 2024, and the transition period for existing providers ended on 1 July 2026 {cite:p}`MiCA2023`, while the United States took a narrower route, enacting the GENIUS Act in July 2025 to regulate payment stablecoins specifically {cite:p}`GENIUSAct2025`; a broader market-structure bill, the CLARITY Act, passed the House in July 2025 but stalled in the Senate, where a procedural vote to open the debate failed by 49 to 50 in September 2026 {cite:p}`CLARITYAct2025`. This regulatory catch-up is proceeding alongside, not instead of, deepening institutional adoption: the SEC's approval of spot Bitcoin and Ether ETFs in 2024 gave traditional investors regulated, exchange-traded access to crypto exposure for the first time {cite:p}`SEC2024SpotBitcoinETP`.

Two further areas remain active but sit more at the periphery of this book's focus. **ESG disclosure**: as sustainable investing has grown, regulators have moved to mandate ESG disclosures and curb greenwashing, led in Europe by the Sustainable Finance Disclosure Regulation (SFDR) {cite:p}`SFDR2019`. **Data and cybersecurity**: reliance on digital platforms and cloud infrastructure has pulled financial regulation into the same orbit as data protection law, including the EU's General Data Protection Regulation (GDPR) {cite:p}`GDPR2016`.

Retail investor protection cuts across several of these: the growth of retail trading on platforms like Robinhood has prompted new rules on execution quality and, in Europe, the ban on PFOF described earlier in this chapter.

## Summary

This chapter opened with a simple problem: savers want liquidity, borrowers want long-term funding, and someone has to reconcile the two. Banks solve it by holding both sides of the mismatch on their own balance sheet, at the cost of bearing liquidity, credit, and interest rate risk themselves. Financial markets solve it differently, by making the claim on those future cash flows tradable, which turns the problem from bearing risk into finding a counterparty and agreeing on a price.

Everything else in this chapter follows from that shift. The asset classes are the different forms that tradable claim can take. The venues (exchanges, inter-dealer broker networks, ECNs, dark pools, systematic internalizers) are the mechanisms that solve the counterparty-finding and pricing problem in practice, combined differently depending on how standardized each asset class is. And regulation exists to keep that price-discovery process fair and the system stable as trading has moved from dealer floors to algorithms.

The next two chapters build directly on this foundation. {ref}`intro_financial_instruments` works out the mechanics and valuation of each instrument type introduced here, and {ref}`market_microstructure` returns to the trading mechanisms (quote-driven, order-driven, and hybrid) that underlie the venues described in this chapter's discussion of market structure.

## Exercises

1. **Liquidity buffer.** A bank has a large number of equal depositors, each of whom withdraws over the next month with probability $p = 5\%$. Withdrawals follow the one-factor model of this chapter with correlation $\rho$. (a) Show that the buffer $b^*$ that keeps the probability of a shortfall at $\alpha$ is $b^* = \Phi\left(\frac{\Phi^{-1}(p)+\sqrt{\rho}\,\Phi^{-1}(1-\alpha)}{\sqrt{1-\rho}}\right)$. (b) Compute $b^*$ for $\alpha = 1\%$ and $\rho = 0.2$. (c) What is the probability of a shortfall if the bank holds a buffer of 10% instead? (d) Explain the effect of deposit insurance in terms of the parameters of the model.

2. **Liquidity versus capital.** A bank funds itself with €90 million of deposits at 1.5% and €10 million of capital. It holds €80 million of loans at 5% and a liquidity buffer of €20 million that yields 2%. Its operating costs are €1 million per year, and it recovers 40% of the value of a defaulted loan. Assume for simplicity that defaulted loans still pay their interest in the year of default. (a) Compute the annual profit before credit losses. (b) Which default rate reduces the profit to zero? (c) Which default rate exhausts the capital of the bank? (d) Describe a situation in which this bank fails although no borrower defaults.

3. **Lit market versus dark pool.** An investor wants to buy 50,000 shares. The lit market quotes €20.00 / €20.04, with enough depth to fill the whole order at the ask. A dark pool matches orders at the midpoint, and the investor expects to fill 40% of the order there. The rest will be bought later at the ask of the lit market. (a) Compute the cost of buying everything in the lit market, relative to the initial midpoint. (b) Compute the expected cost of using the dark pool first if prices do not move. (c) How much does the price have to rise while the investor waits for the dark pool to lose its advantage? (d) Why is a rise in the price while waiting more likely than a fall?

4. **Payment for order flow.** A stock is quoted with a spread of 2 cents. A wholesaler executes retail orders with a price improvement of 0.4 cents per share relative to the best quote, and pays the broker 0.2 cents per share. Trading against retail clients costs the wholesaler 0.1 cents per share in adverse selection. (a) Compute the expected profit of the wholesaler per share, measured against the midpoint. (b) At which adverse selection cost does the business stop being profitable? (c) A competitor offers a price improvement of 0.55 cents and pays the broker 0.05 cents. Which wholesaler does the client prefer, and which one does the broker prefer? (d) Relate your answer to the European ban on PFOF.

5. **Choosing a market structure.** For each of the following trades, propose a market structure and a type of venue, and justify the choice in terms of standardization, liquidity, and information leakage: (a) 200 shares of a large US company, bought by a retail investor; (b) €30 million of a corporate bond that last traded two weeks ago; (c) 1,000 futures contracts on the S&P 500; (d) 5% of the shares of a mid-size European company, sold by a pension fund.
