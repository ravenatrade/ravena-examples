"""Independent matched-distance exercise using one complete UTC day per call."""
from indicator import classify


def compare(bars, prior_high, vah, tolerance, horizon=12):
    """Each bar is (high, low, close). Tolerance is in price units."""
    if horizon < 1 or tolerance < 0 or vah >= prior_high:
        raise ValueError("Check horizon, tolerance and levels")
    first = next((i for i, bar in enumerate(bars) if bar[0] > prior_high), None)
    if first is None or first + horizon >= len(bars):
        return None
    high, _, close = bars[first]
    if classify(high, close, prior_high, vah) != "sweep":
        return None

    def touched(i):
        return any(low <= vah <= high for high, low, _ in bars[i+1:i+1+horizon])

    controls = [i for i in range(first - horizon)
                if bars[i][2] > vah and abs(bars[i][2] - close) <= tolerance]
    if not controls:
        return None
    return int(touched(first)), sum(map(touched, controls)) / len(controls)


if __name__ == "__main__":
    # Invented candles. One qualifying sweep, two earlier controls.
    bars = [(102.5, 101.5, 102)] * 4 + [(104, 100, 102)] + [(102, 101, 101.5)] * 2
    assert compare(bars, 103, 101, 0, 2) == (1, 0.0)
    assert compare(bars[:-1], 103, 101, 0, 2) is None
    assert compare(bars[:5] + bars[:2], 103, 101, 0, 2) == (0, 0.0)
    assert classify(104, 103, 103, 101) == "held or tied"
    print("Illustrative checks passed")
