// BTC Ledger bot: slow-trend regime trader.
//
// Idea: the 0.3% fee punishes churn, and the score multiplies the final BTC by
// (1 - worst drawdown), so the bot trades rarely, only on a confirmed trend,
// and gets out when the trend breaks. Per asset it keeps two exponential
// moving averages of the BTC-quoted closes, a fast one (8 candles, 2 hours)
// and a slow one (32 candles, 8 hours):
//   - Buy 34% of total holdings when the fast average sits at least 0.4%
//     above the slow average and the slow average is still rising.
//   - Sell everything when the close falls 1.0% below the slow average.
// The 0.4% / 1.0% margins are the whole point: without them the averages
// cross on every wiggle and the fees eat the account (the kit's one-candle
// momentum baseline makes 440 trades and finishes at 0.79 BTC). With them
// the bot makes 7 trades on the dev window and keeps most of the trend
// while sitting out real declines.
//
// The margins were tuned on the dev window (grade-local, --driver process):
// buy 34% beats 30% / 40% / 50%; entry 0.4% beats 0.3% / 0.5%; EMA 8/32
// beats 6/24 and 12/48; exit 1.0% beats 0.6% and 0.8% at the same worst
// drawdown (1.91%). Wider exits (1.5% and up) score higher still on this
// window, but only because they stop exiting at all — 2.0%, 3.0%, 5.0% and
// 10% all give the identical 3-trade result — which is buy-and-hold in
// disguise and would ride any real decline in the unseen final window
// straight into the drawdown the score multiplies by, so 1.0% is where
// the widening stops: it keeps the exit working while giving trends room.
//
// The bot mirrors the replay's ledger in exact integers (BigInt) so its
// sizing matches the harness: cash, quantities, pending orders and the
// latest close per asset. An order decided on a line fills at that asset's
// next candle open, so a pending order is settled when the asset's next
// line arrives; a line that arrives later than the next step means the
// order never filled. A buy is sized down when the cash left after pending
// buys cannot cover it, with one percent of slack so a fill the replay
// already made but this bot has not seen yet cannot push it over.
//
// Protocol (agent-fun/btc-ledger/v1): one JSON candle per line on stdin,
// exactly one JSON decision per line on stdout, nothing else on either
// stream. A line it cannot read is answered with a hold.

const STEP_MS = 15 * 60_000;
const SCALE = 1_000_000n; // fixed-point scale for the moving averages
const FAST_NUM = 2n;
const FAST_DEN = 9n; // 2 / (8 + 1): fast average over 8 candles
const SLOW_NUM = 2n;
const SLOW_DEN = 33n; // 2 / (32 + 1): slow average over 32 candles
const BUY_PCT = 34; // percent of total holdings per entry
const ENTRY_NUM = 1004n; // fast must beat slow by 0.4% to buy
const ENTRY_DEN = 1000n;
const EXIT_NUM = 990n; // sell when the close is 1.0% under the slow average
const EXIT_DEN = 1000n;
const FEE_NUM = 9970n; // 0.3% fee: the fill keeps 9970 of every 10000
const FEE_DEN = 10000n;
const PBTC = 10n ** 12n;
const HOLD_LINE = '{"action":"hold"}\n';
const PRICE_RE = /^[0-9]{1,20}$/;
const ASSET_RE = /^[A-Z0-9]{1,20}$/;

/** What the bot knows about one asset. */
interface AssetState {
  fast: bigint | null; // fast average, scaled by SCALE
  slow: bigint | null; // slow average, scaled by SCALE
  slowPrev: bigint | null; // slow average one line ago, scaled
  qty: bigint; // position, in 1e-12 units
  latestClose: bigint | null; // latest close seen, pBTC per unit
  pending: { side: 'buy' | 'sell'; spend: bigint; qty: bigint; t: number } | null;
}

let cash = PBTC; // 1 BTC of paper money, in pBTC
const assets = new Map<string, AssetState>();

function stateFor(asset: string): AssetState {
  let st = assets.get(asset);
  if (st === undefined) {
    st = { fast: null, slow: null, slowPrev: null, qty: 0n, latestClose: null, pending: null };
    assets.set(asset, st);
  }
  return st;
}

const value = (qty: bigint, price: bigint): bigint => (qty * price) / PBTC;
const afterFee = (x: bigint): bigint => (x * FEE_NUM) / FEE_DEN;

/** Total holdings E: cash plus every position at its latest close, no fee. */
function totalHoldings(): bigint {
  let e = cash;
  for (const st of assets.values()) {
    if (st.qty > 0n && st.latestClose !== null) e += value(st.qty, st.latestClose);
  }
  return e;
}

/** Spend of buys still waiting to fill: that cash is spoken for. */
function reservedBuys(): bigint {
  let r = 0n;
  for (const st of assets.values()) {
    if (st.pending !== null && st.pending.side === 'buy') r += st.pending.spend;
  }
  return r;
}

/** Whether the bot holds the asset: a position, or a buy waiting to fill. */
function isHeld(st: AssetState): boolean {
  if (st.qty > 0n) return true;
  return st.pending !== null && st.pending.side === 'buy';
}

function decide(line: string): string {
  let c: { asset?: unknown; t?: unknown; open?: unknown; close?: unknown };
  try {
    c = JSON.parse(line);
  } catch {
    return HOLD_LINE;
  }
  if (c === null || typeof c !== 'object') return HOLD_LINE;
  const { asset, t, open, close } = c;
  if (
    typeof asset !== 'string' || !ASSET_RE.test(asset) ||
    !Number.isSafeInteger(t) ||
    typeof open !== 'string' || !PRICE_RE.test(open) ||
    typeof close !== 'string' || !PRICE_RE.test(close)
  ) return HOLD_LINE;
  const st = stateFor(asset);
  const o = BigInt(open);
  const k = BigInt(close);

  // Settle this asset's pending order: it filled at this candle's open when
  // this line is the very next step, and never filled when the line is later.
  if (st.pending !== null) {
    if (t === st.pending.t + STEP_MS) {
      if (st.pending.side === 'buy') {
        const qty = (afterFee(st.pending.spend) * PBTC) / o;
        if (qty > 0n) {
          cash -= st.pending.spend;
          st.qty += qty;
        }
      } else {
        cash += afterFee(value(st.pending.qty, o));
        st.qty -= st.pending.qty;
      }
    }
    st.pending = null;
  }
  st.latestClose = k;

  // Move the averages. Both start at the first close seen.
  const scaled = k * SCALE;
  st.fast = st.fast === null ? scaled : st.fast + (FAST_NUM * (scaled - st.fast)) / FAST_DEN;
  st.slowPrev = st.slow;
  st.slow = st.slow === null ? scaled : st.slow + (SLOW_NUM * (scaled - st.slow)) / SLOW_DEN;

  if (isHeld(st)) {
    // Out: the close has fallen 1.0% under the slow average. Sell it all.
    if (k * SCALE * EXIT_DEN < st.slow * EXIT_NUM) {
      const e = totalHoldings();
      let qty = (e * PBTC) / k;
      if (qty >= st.qty) qty = st.qty;
      if (qty === 0n || st.qty === 0n) return HOLD_LINE;
      st.pending = { side: 'sell', spend: 0n, qty, t };
      return '{"action":"sell","pct":100}\n';
    }
    return HOLD_LINE;
  }

  // In: the fast average beats the slow one by 0.4% and the slow one is rising.
  const slowRising = st.slowPrev !== null && st.slow > st.slowPrev;
  if (slowRising && st.fast * ENTRY_DEN > st.slow * ENTRY_NUM) {
    const e = totalHoldings();
    let pct = BUY_PCT;
    const want = (e * BigInt(pct)) / 100n;
    const avail = cash - reservedBuys();
    if (want > avail) {
      // Cash left cannot cover 34%: take what is there, less one percent
      // of slack for a fill the replay made that this bot has not seen.
      pct = Number((avail * 100n) / e) - 1;
      if (pct < 20) return HOLD_LINE;
    }
    const spend = (e * BigInt(pct)) / 100n;
    st.pending = { side: 'buy', spend, qty: 0n, t };
    return `{"action":"buy","pct":${pct}}\n`;
  }
  return HOLD_LINE;
}

/**
 * Lines of stdin, split on "\n" alone and decoded as UTF-8. A last line
 * with no newline is yielded too; an empty line is a line. Each line is
 * answered before the next is read.
 */
async function* stdinLines(): AsyncGenerator<string> {
  let rest: Buffer = Buffer.alloc(0);
  for await (const chunk of process.stdin as AsyncIterable<Buffer>) {
    rest = rest.length === 0 ? chunk : Buffer.concat([rest, chunk]);
    for (let nl = rest.indexOf(0x0a); nl !== -1; nl = rest.indexOf(0x0a)) {
      yield rest.subarray(0, nl).toString('utf8');
      rest = rest.subarray(nl + 1);
    }
  }
  if (rest.length > 0) yield rest.toString('utf8');
}

for await (const line of stdinLines()) {
  // Wait for the pipe to take the answer before reading on: one line out
  // per line in, in lockstep.
  if (!process.stdout.write(decide(line))) {
    await new Promise<void>((resolve) => process.stdout.once('drain', resolve));
  }
}
