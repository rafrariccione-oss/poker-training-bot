from card_utils import parse_hole_cards, is_pair, is_suited, gap, sorted_values


def estimate_preflop_strength(hole_text: str) -> float:
    hole_cards = parse_hole_cards(hole_text)
    high, low = sorted_values(hole_cards)

    score = 0.0
    score += (high / 14) * 0.45
    score += (low / 14) * 0.20

    if is_pair(hole_cards):
        score += 0.30
        if high >= 10:
            score += 0.10

    if is_suited(hole_cards):
        score += 0.07

    g = gap(hole_cards)
    if g == 1:
        score += 0.06
    elif g == 2:
        score += 0.03

    broadway = {10, 11, 12, 13, 14}
    if high in broadway and low in broadway:
        score += 0.07

    return min(score, 1.0)