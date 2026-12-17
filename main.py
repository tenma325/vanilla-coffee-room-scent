"""A saucepan of water that perfumes a room like a cafe doorway.

Nothing in this recipe is sprayed, worn or burned as a candle:
it is a simmer pot, the oldest room scent there is. Water
carries the perfume as steam, whole coffee beans give the
steam its first dark note, a split vanilla pod sweetens the
middle of it, cinnamon adds warmth at the edges, and orange
peel floats a bright top note over everything so the room
smells inviting rather than heavy. The luxury the bounty
asks for is proportion, not price: every ingredient is an
ordinary kitchen item, measured exactly, warmed gently, and
never allowed to boil hard or run dry. The closing lines of
the recipe state its limits plainly, because a room scent
that needs safety fine print should print it in the recipe.
"""

from pathlib import Path

ENTRY = """Vanilla Coffee Room Scent (simmer pot, room scent only)
Ingredients: 750 ml water; 2 tablespoons whole coffee beans, lightly crushed; 1 vanilla pod, split and scraped; 1 cinnamon stick (about 8 cm); the peel of half an orange, in wide strips; 1 teaspoon brown sugar.
1. Put everything in a small saucepan and add the water last, so the coffee beans and vanilla seeds are fully covered.
2. Bring it just to a simmer over low heat, then drop to the lowest setting; never let it boil hard or run dry.
3. Simmer uncovered for 20-30 minutes, topping up with a splash of hot water whenever the level falls by a third.
4. Set the warm pan on a heatproof mat in the room, lid off, and let the steam scent the space for up to 2 hours; extinguish the heat before leaving it.
Scent: the first breath is fresh espresso, then warm vanilla and cinnamon soften it into something like the doorway of a small luxury cafe, with the orange peel keeping the sweetness bright instead of heavy.
Room scent only - do not apply to skin, and the recipe uses no alcohol and no flammable solvents."""


def amounts_are_measured(text: str) -> bool:
    """Check the headline ingredients carry exact quantities.

    Perfume recipes fail as vibes and succeed as measures,
    so the helper requires the water volume, the spoonfuls
    of beans and the single split pod to be stated outright.
    """
    return "750 ml water" in text and "2 tablespoons whole coffee beans" in text and "1 vanilla pod" in text


def both_lead_notes_present(text: str) -> bool:
    """Check coffee and vanilla each appear at least twice.

    A vanilla-coffee scent owes the reader both headliners
    in the ingredient list and again in the description of
    the finished smell, so the helper counts both names.
    """
    return text.count("coffee") >= 2 and text.count("vanilla") >= 2


def limits_printed_at_the_end(text: str) -> bool:
    """Check the room-scent-only limits are stated, not implied.

    Skin application and flammable solvents are both ruled
    out by the brief, so the recipe must say so in words a
    reader cannot miss at the bottom of the card.
    """
    return "do not apply to skin" in text and "no flammable solvents" in text


def smell_is_described(text: str) -> bool:
    """Check the recipe promises a smell, not just a method.

    Steps alone cannot sell a scent, so the helper requires
    the descriptive paragraph that opens on fresh espresso
    before the vanilla softens it.
    """
    return "Scent: the first breath is fresh espresso" in text


def peel_does_the_brightening(text: str) -> bool:
    """Check the orange peel is credited with keeping things bright.

    Coffee, vanilla and cinnamon can slump into heaviness,
    so the peel has one job in this recipe and the helper
    checks it is both listed and thanked for doing it.
    """
    return "peel of half an orange" in text and "orange peel keeping the sweetness bright" in text


def method_is_gentle_and_numbered(text: str) -> bool:
    """Check four numbered steps that protect the gentle simmer.

    A hard boil would scorch the perfume into soup, so the
    helper requires the numbered method and its explicit
    warning to keep the pot at a bare simmer throughout.
    """
    return all(f"{n}." in text for n in (1, 2, 3, 4)) and "never let it boil hard" in text


def next_day_advice() -> str:
    """Return advice for giving the same pot a second evening.

    Covered and chilled overnight, the mixture reheats well
    once: the coffee mellows, the vanilla deepens, and one
    fresh strip of peel restores the brightness that the
    first evening's steam carried out of the room.
    """
    return "Second evening: chill the pot overnight, reheat gently, and refresh the peel."


def main() -> None:
    assert amounts_are_measured(ENTRY), "exact quantities are required"
    assert both_lead_notes_present(ENTRY), "coffee and vanilla must both lead"
    assert limits_printed_at_the_end(ENTRY), "the safety limits must be printed"
    assert smell_is_described(ENTRY), "a scent description is required"
    assert peel_does_the_brightening(ENTRY), "the peel must keep the scent bright"
    assert method_is_gentle_and_numbered(ENTRY), "numbered gentle steps are required"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(next_day_advice())


if __name__ == "__main__":
    main()
