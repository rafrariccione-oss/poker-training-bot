import random
from preflop_eval import estimate_preflop_strength


class SimplePreflopAgent:

    def __init__(self, name="Agent", profile=None):
        self.name = name
        self.profile = profile or {
            "raise_threshold": 0.75,
            "call_threshold": 0.50,
            "aggression": 0.5,
            "bluff_freq": 0.05,
            "free_raise_freq": 0.10,
        }

    def act(self, state: dict) -> dict:
        hole_text = state["hole_cards"]
        legal_actions = state.get("legal_actions", [])
        to_call = state.get("to_call", 0)
        min_raise = state.get("min_raise", 0)

        strength = estimate_preflop_strength(hole_text)

        raise_threshold = self.profile["raise_threshold"]
        call_threshold = self.profile["call_threshold"]
        aggression = self.profile["aggression"]
        bluff_freq = self.profile["bluff_freq"]
        free_raise_freq = self.profile["free_raise_freq"]

        print(f"[{self.name}] cards={hole_text} strength={strength:.2f}")

        # 1. spot gratis: check o raise
        if to_call == 0 and "check" in legal_actions:
            if "raise" in legal_actions:
                if strength >= raise_threshold:
                    return {
                        "action": "raise",
                        "amount": min_raise,
                        "reason": f"strong hand in free spot, strength {strength:.2f}"
                    }

                if strength >= call_threshold and random.random() < free_raise_freq:
                    return {
                        "action": "raise",
                        "amount": min_raise,
                        "reason": f"free spot aggression, strength {strength:.2f}"
                    }

                if random.random() < bluff_freq:
                    return {
                        "action": "raise",
                        "amount": min_raise,
                        "reason": f"bluff/probe in free spot, bluff_freq={bluff_freq:.2f}"
                    }

            return {
                "action": "check",
                "reason": "free check"
            }

        # 2. raise standard
        if strength >= raise_threshold and "raise" in legal_actions:
            return {
                "action": "raise",
                "amount": min_raise,
                "reason": f"strength {strength:.2f} >= raise_threshold {raise_threshold:.2f}"
            }

        # 3. call standard
        if strength >= call_threshold and "call" in legal_actions:
            playable_raise_chance = aggression * 0.15

            if "raise" in legal_actions and strength >= (call_threshold + 0.10):
                if random.random() < playable_raise_chance:
                    return {
                        "action": "raise",
                        "amount": min_raise,
                        "reason": f"aggressive raise with playable hand, strength {strength:.2f}"
                    }

            return {
                "action": "call",
                "reason": f"strength {strength:.2f} >= call_threshold {call_threshold:.2f}"
            }

        # 4. fold
        if "fold" in legal_actions:
            return {
                "action": "fold",
                "reason": f"strength {strength:.2f} below thresholds"
            }

        raise ValueError("Nessuna azione legale disponibile")