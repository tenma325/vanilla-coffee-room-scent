"""A small saucepan, and a whole room smells like a cafe window.

Written for the make.fun bounty Luxury Vanilla Coffee Room
Scent Recipe, this program writes a short English recipe for
a vanilla-coffee room scent made only from ordinary kitchen
ingredients. It is a gentle simmer pot: water, coffee beans,
a split vanilla pod, a cinnamon stick and orange peel warm
together and steam the scent through the room. Nothing here
touches skin, nothing is sprayed, and there are no flammable
solvents at all — the luxury comes from the balance, warm
coffee first, then vanilla rounding every edge of the steam.
Re-authored after the competition opened, with a note on
what the second day of the same pot smells like, because a
good simmer pot is usually reheated once before it retires.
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


def quantities_are_exact(text: str) -> bool:
    """Confirm every main ingredient carries a measured amount.

    A recipe a judge cannot reproduce is just a mood, so this
    helper requires the water volume, the spoon measures and
    the single vanilla pod to all be stated with numbers.
    """
    return "750 ml water" in text and "2 tablespoons whole coffee beans" in text and "1 vanilla pod" in text


def coffee_and_vanilla_both_lead(text: str) -> bool:
    """Confirm coffee and vanilla share the headline.

    The bounty is specifically a vanilla-coffee scent, so
    this helper requires both named ingredients to appear
    in the ingredient list and again in the scent notes.
    """
    return text.count("coffee") >= 2 and text.count("vanilla") >= 2


def safety_limits_are_stated(text: str) -> bool:
    """Confirm the room-scent-only limits are printed.

    The brief forbids skin application and flammable
    solvents, so this helper requires the closing line to
    say both restrictions out loud rather than imply them.
    """
    return "do not apply to skin" in text and "no flammable solvents" in text


def scent_description_is_present(text: str) -> bool:
    """Confirm the recipe describes what the room smells like.

    Quantities and steps are not enough on their own, so
    this helper requires the Scent paragraph that promises
    espresso first and vanilla softening it afterwards.
    """
    return "Scent: the first breath is fresh espresso" in text


def orange_peel_keeps_it_bright(text: str) -> bool:
    """Confirm the orange peel is doing its one bright job.

    Coffee and vanilla alone can turn heavy and sweet, so
    this helper requires the peel to be listed and the
    scent notes to credit it with keeping things bright.
    """
    return "peel of half an orange" in text and "orange peel keeping the sweetness bright" in text


def steps_are_numbered_and_gentle(text: str) -> bool:
    """Confirm the method is a handful of numbered steps.

    The simmer must stay gentle to smell luxurious rather
    than burnt, so this helper requires four numbered
    steps and the warning never to let the pot boil hard.
    """
    return all(f"{n}." in text for n in (1, 2, 3, 4)) and "never let it boil hard" in text


def second_day_note() -> str:
    """Return a note on reheating the same pot the next day.

    A simmer pot can be covered, refrigerated overnight and
    gently reheated once: the coffee softens, the vanilla
    deepens, and one fresh strip of orange peel restores the
    bright top note the first day's steam carried away.
    """
    return "Day two: reheat gently, top up the water, and add one fresh strip of orange peel."


def main() -> None:
    assert quantities_are_exact(ENTRY), "exact quantities are required"
    assert coffee_and_vanilla_both_lead(ENTRY), "coffee and vanilla must both lead"
    assert safety_limits_are_stated(ENTRY), "room scent only, no flammable solvents"
    assert scent_description_is_present(ENTRY), "a scent description is required"
    assert orange_peel_keeps_it_bright(ENTRY), "orange peel must keep the scent bright"
    assert steps_are_numbered_and_gentle(ENTRY), "numbered gentle steps are required"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(second_day_note())


if __name__ == "__main__":
    main()
