RANK_TO_VALUE = {
    "1": 14,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "t": 10,
    "j": 11,
    "q": 12,
    "k": 13,
}

VALID_SUITS = {"h", "c", "s", "d"}


def parse_card(card: str) -> dict:
    card = card.strip().lower()

    if len(card) != 2:
        raise ValueError(f"Carta non valida: {card}")

    rank = card[0]
    suit = card[1]

    if rank not in RANK_TO_VALUE:
        raise ValueError(f"Rank non valido: {card}")

    if suit not in VALID_SUITS:
        raise ValueError(f"Seme non valido: {card}")

    return {
        "raw": card,
        "rank": rank,
        "suit": suit,
        "value": RANK_TO_VALUE[rank],
    }


def parse_hole_cards(text: str) -> list[str]:
    text = text.strip().lower().replace(" ", "")

    if len(text) != 4:
        raise ValueError(f"Hole cards non valide: {text}")

    c1 = text[:2]
    c2 = text[2:]

    parse_card(c1)
    parse_card(c2)

    return [c1, c2]


def card_value(card: str) -> int:
    return parse_card(card)["value"]


def is_pair(hole_cards: list[str]) -> bool:
    return hole_cards[0][0] == hole_cards[1][0]


def is_suited(hole_cards: list[str]) -> bool:
    return hole_cards[0][1] == hole_cards[1][1]


def gap(hole_cards: list[str]) -> int:
    return abs(card_value(hole_cards[0]) - card_value(hole_cards[1]))


def sorted_values(hole_cards: list[str]) -> tuple[int, int]:
    v1 = card_value(hole_cards[0])
    v2 = card_value(hole_cards[1])
    return max(v1, v2), min(v1, v2)