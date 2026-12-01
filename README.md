# Financial Future Planner v4

A two-tab Python + Streamlit finance class project: **Mortgage / Loan Planner** and **Retirement Planner**. It uses **four required loan inputs** and **five required retirement inputs**, with optional settings hidden in expanders. No sign-in, bank connection, database, paid service, or market-data API.

## What's new in v4

The original **two working tabs** are preserved, with **4 required loan inputs** and **5 required retirement inputs**. Optional financial assumptions remain inside expanders. The main dashboard now has an improved light design.

New in the Retirement tab:

1. **Retirement Life Simulator**: a monthly record of starting balance, investment return, funded withdrawal, unfunded spending and ending balance after retirement, plus a yearly summary, chart and two CSV exports. Contributions stop at retirement, but investment returns continue.
2. **Model-supported monthly spending**: estimates the amount fundable in at least **80%, 90% and 95% of illustrative Monte Carlo return paths**, while still showing the success rate for the user's desired monthly income. **These are simulation-based model limits, not guaranteed safe withdrawals.**
3. **Inflation & Purchasing Power**: real (today's money) and nominal (future-money) charts for monthly retirement spending and account balances, with an inflation-adjusted table and CSV.
4. **Dashboard redesign**: updated header, consistent summary cards and clearer sections.
5. **Five-page combined PDF report**: includes a new page showing sustainable-spending assumptions, retirement drawdown checkpoints and an inflation chart.

**To upgrade an existing v3.4 GitHub deployment**, replace **`app.py`, `finance.py` and `report.py` together** using the matching v4 files. The unchanged `requirements.txt` can remain. You may also upload this README, `TEACHER_GUIDE.md`, and `tests/` so your teacher can inspect the new calculations.

## Loan Planner

Required inputs: principal, annual loan rate, term (years), extra monthly principal payment.

Outputs: monthly loan payment, total interest, payoff date, amortization schedule, interest and time saved by extra payments, payoff milestones, loan-rate and extra-payment scenarios, a mortgage-prepay-versus-invest comparison, investment-return stress tests, interactive charts, financial insights, and CSV export. Loan start date and optional mortgage escrow costs are in Advanced Settings.

## Retirement Planner

Required inputs: current age, retirement age, current savings, monthly contribution, target monthly retirement income.

Optional assumptions: expected nominal return, inflation, return volatility, plan-through age (default 100), and Monte Carlo sample count (default 1,000). **No withdrawal percentage to enter.** The MNT example defaults to **MNT 10,000,000** monthly spending.

Outputs: savings projected at retirement, retirement funding need for all withdrawals to planning age, surplus/shortfall, monthly savings needed, sustainable monthly spending, modeled depletion age, earliest feasible retirement age, Monte Carlo fan chart, simulated probability of paying every retirement withdrawal, and illustrative contribution needed for an 80% simulated spending-success rate. What-if analysis and CSV downloads are included. v4 also shows the year-by-year retirement cash flow (including withdrawals *actually funded* and spending shortfalls), model-supported spending at 80/90/95% Monte Carlo success targets, and nominal versus inflation-adjusted purchasing-power charts.

### How the retirement calculation works

1. Convert annual nominal return and inflation to an inflation-adjusted monthly return:

   `r = ((1 + nominal_return) / (1 + inflation)) ** (1/12) - 1`

2. Project current savings plus monthly deposits until retirement. Contributions are treated as constant in **today's purchasing power** and end upon retirement.
3. At retirement, calculate the present value of the chosen monthly spending for the number of months through the planning age:

   `required_capital = sum(monthly_spending / (1 + r) ** month for month in 1..months_retired)`

4. After retirement the model **continues growing the investment balance** each month, then pays the target monthly spending. It checks whether any withdrawal is unaffordable.
5. The separate Monte Carlo model varies investment returns across many paths. For the 80% goal it computes the smallest pre-retirement saving level required to fund every withdrawal along each path, and selects the 80th percentile of those required savings.

6. The new v4 **Life Simulator** records real monthly investment growth, retirement withdrawals, unmet spending and ending balance for every month after retirement.
7. The **80% / 90% / 95% monthly spending** thresholds calculate each simulated path's monthly spending capacity as the retirement portfolio divided by the discounted cost of 1 unit withdrawn every month. The results are sorted to obtain empirical success thresholds, with the same random seed and return paths as the existing Monte Carlo model.
8. **Purchasing Power** converts a real amount to a nominal amount at a future age: `nominal = real * (1 + inflation) ** years_since_today`. Changing from real to nominal units does not change the purchasing power of the underlying plan.

**Caution:** The deterministic calculation assumes constant returns; the Monte Carlo model assumes independent annual lognormal returns and constant inflation. Neither predicts actual returns or life expectancy. The planning age is a *budget horizon*, not a lifespan prediction.

## Currency and input formatting

Choose USD ($), MNT (₮), or EUR (€). This changes formatting and sample defaults, **not exchange rates**. All eight money fields accept grouped thousands, e.g. `5000000` or `5,000,000`, and format on Enter or blur. Decimals up to two places are supported, while invalid input retains the last accepted value. PDFs render currency as ISO codes (e.g. `MNT`) for portability.

## Project structure

```text
app.py                         Streamlit app, UI and Plotly charts
finance.py                     Independent finance, amortization, drawdown & Monte Carlo math
report.py                      Combined PDF report generation
requirements.txt               Deployment libraries
README.md                      Setup and calculations
TEACHER_GUIDE.md               4-minute teacher demonstration and formulas
.streamlit/config.toml         Optional theme
.github/workflows/tests.yml    Automated GitHub Actions tests
tests/                          Calculation and UI wiring tests
```

## Deploy / update from GitHub

1. Extract the project ZIP; **do not upload the ZIP itself**.
2. Upload the project files to your existing GitHub repository. Place `app.py`, `finance.py`, `report.py`, and `requirements.txt` in the repository's **top-level directory** (not inside another folder).
3. For upgrading from v3.4, at minimum replace **`app.py`, `finance.py`, `report.py` together** and click **Commit changes**.
4. Your connected Streamlit Cloud app should redeploy. If you see an ImportError, confirm all three Python files belong to the same version and read **Manage app -> Logs**.

First-time deployment: go to https://share.streamlit.io, connect your GitHub repository, select branch `main` and the main file `app.py`.

## Local run in Cursor on Windows

Open the extracted folder in Cursor; select **Terminal -> New Terminal** and run:

```bat
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

To run tests:

```bat
py -m pip install pytest pypdf
py -m pytest -q
py tests/smoke_app_mock.py
```

## Limitations

- Loan rates and investing returns are hypothetical; no prepayment penalties, missed payments, loan-specific taxes, or lender rounding rules.
- Mortgage versus investing uses the same fixed monthly **nominal** budget and excludes investment fees/taxes and liquidity differences.
- Retirement balances, savings, and withdrawals are in **today's money**. This implies nominal contributions and withdrawals rise with inflation.
- Returns during retirement are included. The return assumption is not guaranteed, especially across a 40- to 50-year horizon.
- Monte Carlo uses independently sampled annual returns, fixed inflation, and a fixed seed so classroom demonstrations are reproducible; it does not model changing regimes, taxes, fees, pension income, or asset allocation.
- The 80% simulated savings goal and the v4 80%, 90%, 95% simulated spending thresholds are **classroom examples**, not guarantees or recommended withdrawal strategies.

**For education and scenario planning only, not financial advice.**
