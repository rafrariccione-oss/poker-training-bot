from simple_preflop_agent import SimplePreflopAgent
from profiles import tight_profile, aggro_profile, station_profile


tight_agent = SimplePreflopAgent("TIGHT", tight_profile)
aggro_agent = SimplePreflopAgent("AGGRO", aggro_profile)
station_agent = SimplePreflopAgent("STATION", station_profile)

agents = [tight_agent, aggro_agent, station_agent]


test_hands = [
    "1h1d",
    "1hkd",
    "qhjs",
    "th9h",
    "7h2c",
]


NUM_RUNS = 50


stats = {
    agent.name: {"raise": 0, "call": 0, "fold": 0, "check": 0}
    for agent in agents
}


for _ in range(NUM_RUNS):

    for hand in test_hands:

        state = {
            "hole_cards": hand,
            "legal_actions": ["fold", "call", "raise"],
            "to_call": 2,
            "min_raise": 6,
        }

        for agent in agents:
            decision = agent.act(state)
            action = decision["action"]
            stats[agent.name][action] += 1

    # test spot gratis
    free_state = {
        "hole_cards": "th9h",
        "legal_actions": ["check", "raise"],
        "to_call": 0,
        "min_raise": 6,
    }

    for agent in agents:
        decision = agent.act(free_state)
        action = decision["action"]
        stats[agent.name][action] += 1


print("\n\n========== RISULTATI ==========\n")

for agent_name, actions in stats.items():

    total = sum(actions.values())

    print(agent_name)
    for action, count in actions.items():
        perc = (count / total) * 100
        print(f"  {action}: {count} ({perc:.1f}%)")

    print()