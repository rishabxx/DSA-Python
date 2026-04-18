"""
Problem 2: Best Time to Buy and Sell Stock
Difficulty: Easy
Topic: Arrays, Greedy / Sliding Window
LeetCode: #121

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
You are given prices[i] = the price of a stock on day i.
You may buy on ONE day and sell on a LATER day.
Return the maximum profit. If no profit is possible, return 0.

Constraints:
  - Must buy BEFORE selling (can't sell and then buy)
  - Only ONE transaction allowed (one buy, one sell)
  - Cannot sell on the same day you buy

Example:
  Input:  [7, 1, 5, 3, 6, 4]
  Output: 5   (buy on day 1 at price 1, sell on day 4 at price 6)

═══════════════════════════════════════════════════════════════
APPROACH: One-Pass Greedy
═══════════════════════════════════════════════════════════════

Key insight: To maximize profit = sell_price - buy_price,
  - We want to BUY at the LOWEST price seen so far.
  - We want to SELL at the HIGHEST price AFTER that buy.

So as we scan left to right:
  - Keep track of min_price seen so far (best buy day encountered).
  - At each day, compute profit = current_price - min_price.
  - Update max_profit with this.

Why is this greedy correct?
  If the optimal buy day is at index i and sell day at index j (i<j),
  then min_price will equal prices[i] when we process index j,
  because min_price tracks the minimum from index 0 to the current index.

═══════════════════════════════════════════════════════════════
VISUAL TRACE
═══════════════════════════════════════════════════════════════

prices = [7, 1, 5, 3, 6, 4]

         7    1    5    3    6    4
         ─    ─    ─    ─    ─    ─
min:     7    1    1    1    1    1    (running min)
profit:  0    0    4    2    5    3    (price - min)
max_p:   0    0    4    4    5    5    (running max profit)

Answer: max_profit = 5  (buy at 1, sell at 6)

prices = [7, 6, 4, 3, 1]:  (strictly decreasing — no profit)
         7    6    4    3    1
min:     7    6    4    3    1
profit:  0    0    0    0    0
Answer:  0  ✓
"""

def max_profit(prices: list[int]) -> int:
    # Initialize: worst possible buy price (will be updated on first element)
    # Using float('inf') so ANY real price will be smaller
    min_price = float('inf')

    # Track the maximum profit we've found so far
    # Initialized to 0: return 0 if it's never profitable to trade
    max_profit = 0

    for price in prices:
        if price < min_price:
            # Found a new "cheapest" buying opportunity.
            # Update our best buy day — future sells will use this lower price.
            min_price = price
        elif price - min_price > max_profit:
            # Selling today (at `price`) after buying at `min_price` gives
            # a better profit than anything we've seen before. Update it.
            max_profit = price - min_price

        # Note: We use elif because if price < min_price, we wouldn't sell
        # (profit would be negative). The elif handles: price >= min_price.

    return max_profit


# ── Alternative: explicit max computation at each step ────────────────────────
def max_profit_v2(prices: list[int]) -> int:
    """Same logic, written more compactly with max(). Identical performance."""
    min_price = float('inf')
    best = 0
    for price in prices:
        min_price = min(min_price, price)
        best = max(best, price - min_price)
    return best


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Standard case: buy at 1, sell at 6
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5, "Basic case failed"

    # Decreasing prices → no profit possible
    assert max_profit([7, 6, 4, 3, 1])    == 0, "Declining prices failed"

    # Only two elements — buy then sell
    assert max_profit([1, 2])              == 1, "Two element case failed"

    # Buy on day 0, sell on last day
    assert max_profit([1, 5])              == 4, "First-last case failed"

    # All same prices → no profit
    assert max_profit([3, 3, 3])           == 0, "Flat prices failed"

    # Single element → can't trade
    assert max_profit([5])                 == 0, "Single element failed"

    # Dip then spike
    assert max_profit([2, 4, 1, 7])        == 6, "Dip-then-spike failed"

    # Both versions match
    for prices in [[7,1,5,3,6,4], [7,6,4,3,1], [1,2], [2,4,1,7]]:
        assert max_profit(prices) == max_profit_v2(prices)

    print("✅ All tests passed!")
