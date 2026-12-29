"""GardenLab Pest Identifier - symptoms in, likely culprit out."""
from dataclasses import dataclass

@dataclass
class Pest:
    name: str
    symptoms: set[str]
    hosts: set[str]
    organic_control: str
    beneficial_warning: str = ""

PESTS = [
    Pest("Aphids", {"curled leaves", "sticky honeydew", "clusters on shoots", "ants present"},
         {"tomato", "chilli", "rose", "beans"},
         "Blast with water, then neem oil spray in evening",
         "Ladybirds and lacewings eat aphids - spray only heavy infestations"),
    Pest("Whitefly", {"white insects fly up", "yellowing leaves", "sticky honeydew"},
         {"tomato", "brinjal", "chilli"},
         "Yellow sticky traps + neem oil underside of leaves"),
    Pest("Caterpillars", {"chewed holes", "droppings on leaves", "visible larvae"},
         {"cabbage", "tomato", "cauliflower"},
         "Hand-pick at dawn; Bt (Bacillus thuringiensis) spray"),
    Pest("Spider mites", {"fine webbing", "speckled leaves", "bronze leaves"},
         {"brinjal", "beans", "rose"},
         "Raise humidity, strong water jet, sulphur spray if severe",
         "Predatory mites control them - avoid broad-spectrum sprays"),
    Pest("Slugs & snails", {"ragged holes", "slime trails", "night damage"},
         {"lettuce", "cabbage", "strawberry"},
         "Beer traps, copper tape, collect after rain at night"),
    Pest("Fruit borer", {"holes in fruit", "wilting shoot tips", "droppings on fruit"},
         {"tomato", "brinjal", "okra"},
         "Remove bored fruit, pheromone traps, neem seed kernel extract"),
    Pest("Leaf miners", {"winding trails in leaves", "blotches on leaves"},
         {"spinach", "beetroot", "tomato"},
         "Remove mined leaves, cover with insect net"),
    Pest("Mealybugs", {"white cottony clusters", "sticky honeydew", "stunted growth"},
         {"hibiscus", "papaya", "chilli"},
         "Dab with alcohol swab; neem + soap spray"),
]

def identify(symptoms: set[str], host: str | None = None) -> list[tuple[Pest, int]]:
    """Score pests by symptom overlap; host match adds a bonus."""
    scored = []
    for pest in PESTS:
        score = len(symptoms & pest.symptoms) * 2
        if host and host in pest.hosts:
            score += 1
        if score:
            scored.append((pest, score))
    return sorted(scored, key=lambda x: x[1], reverse=True)

def all_symptoms() -> list[str]:
    seen: set[str] = set()
    for pest in PESTS:
        seen |= pest.symptoms
    return sorted(seen)

def action_level(infested_plants: int, total_plants: int) -> str:
    pct = infested_plants / total_plants * 100 if total_plants else 0
    if pct < 10: return "monitor - natural enemies may handle it"
    if pct < 30: return "treat affected plants only"
    return "treat whole bed and review prevention (nets, rotation, spacing)"

def main() -> None:
    cases = [
        ({"curled leaves", "sticky honeydew", "ants present"}, "chilli"),
        ({"ragged holes", "slime trails"}, "lettuce"),
        ({"holes in fruit", "wilting shoot tips"}, "brinjal"),
        ({"fine webbing", "speckled leaves"}, "beans"),
    ]
    for symptoms, host in cases:
        print(f"\nHost: {host} | Symptoms: {sorted(symptoms)}")
        for pest, score in identify(symptoms, host)[:2]:
            print(f"  Likely: {pest.name} (score {score})")
            print(f"    Control: {pest.organic_control}")
            if pest.beneficial_warning:
                print(f"    Note: {pest.beneficial_warning}")
    print(f"\nKnown symptoms in database: {len(all_symptoms())}")
    print("Action level 6/40 plants:", action_level(6, 40))
    print("Action level 18/40 plants:", action_level(18, 40))

if __name__ == "__main__":
    main()
