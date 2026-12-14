"""The aisles PantryRank ranks. One place for what differs between them: the main ingredient, the grade bands,
the sanity limits for its percentage, and the data file.

An aisle goes live on the site once its data file holds at least MIN_LIVE verified products. Until then its page says
"coming soon". Every product in a file was read from the shop's own page (see data/README.md).
"""
import os, json

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
MIN_LIVE = 12

AISLES = {
    "sausages": dict(
        name="Sausages", file="sausages.json", ingredient="pork", ing="pork", ing_cap="Pork", thing="pork sausages", one="sausage",
        limits=(42, 100),  # UK legal minimum for a pork sausage is 42% pork
        h1="Pork sausages, ranked by the pork you get",
        faq=[("How much pork has to be in a pork sausage?", "In the UK a product called a pork sausage must contain at least 42% pork. The cheapest packs often sit close to that, while premium packs can reach 90% or more."),
             ("Why rate on price per kg of pork, not price per kg?", "Two packs can cost the same per kg but contain very different amounts of pork. Dividing the shelf price by the pork actually in the pack shows what you really pay for the meat."),
             ("Do offers change the grade?", "No. We rate on the regular shelf price so a grade doesn't jump around with short promotions. Current offers are shown alongside.")],
        bands=[("A", "Excellent", 7, "Under £7 /kg"), ("B", "Good", 10, "£7 – £9.99 /kg"), ("C", "Fair", 12, "£10 – £11.99 /kg"),
               ("D", "Low", 14, "£12 – £13.99 /kg"), ("E", "Poor", 1e9, "£14+ /kg")]),
    "jam": dict(
        name="Jam", file="jam.json", ingredient="fruit", ing="fruit", ing_cap="Fruit", thing="strawberry jams", one="jar",
        limits=(20, 100), pct_label="Fruit used per 100g of jam", inpack="Fruit used to make the jar",
        lede="We take each jar's shelf price and divide it by the fruit that went into it, from the label line 'prepared with Xg of fruit per 100g'.",
        h1="Strawberry jam, ranked by the fruit you get",
        faq=[("What does 'prepared with 45g of fruit per 100g' mean?", "It is the label's way of saying how much fruit went into making 100g of jam. It is not the fruit left in the jar, because cooking drives off water. We use it because every jam has to state it, so it is the one fair figure to compare."),
             ("Why does the fruit figure matter?", "A jar with more fruit costs more to make, so a low shelf price can hide a low fruit content. Dividing the shelf price by the fruit used shows what you pay for the fruit itself."),
             ("What's the difference between jam, conserve and preserve?", "In the shops we checked the names are used loosely, so we compare them on the same sum. Higher-fruit jars are usually labelled conserve, preserve or extra jam. Check the label for the actual fruit figure."),
             ("Do offers change the grade?", "No. We rate on the regular shelf price. Current offers are shown on each product page.")],
        bands=[("A", "Excellent", 5, "Under £5 /kg"), ("B", "Good", 10, "£5 – £9.99 /kg"), ("C", "Fair", 15, "£10 – £14.99 /kg"),
               ("D", "Low", 20, "£15 – £19.99 /kg"), ("E", "Poor", 1e9, "£20+ /kg")]),
    "ready-meals": dict(
        name="Ready meals", file="ready-meals.json", ingredient="beef", ing="beef", ing_cap="Beef", thing="beef lasagnes", one="lasagne",
        limits=(3, 100),
        h1="Beef lasagne, ranked by the beef you get",
        faq=[("Why compare lasagnes on the beef?", "Beef is the dearest ingredient in a lasagne. Two lasagnes can cost the same per kg but hold very different amounts of beef, so dividing the shelf price by the beef in the pack shows what you pay for the meat."),
             ("Are chilled and frozen lasagnes mixed together?", "Yes. Frozen packs are marked as frozen in their notes. The sum is the same, but frozen and chilled lasagnes are not the same product, so compare like with like if that matters to you."),
             ("What about the beef percentage?", "We use the percentage the label gives for beef. Where a label gave beef and another meat as separate figures, we used the beef figure only. We left out packs where the beef figure was unclear."),
             ("Do offers change the grade?", "No. We rate on the regular shelf price. Current offers are shown on each product page.")],
        bands=[("A", "Excellent", 30, "Under £30 /kg"), ("B", "Good", 40, "£30 – £39.99 /kg"), ("C", "Fair", 50, "£40 – £49.99 /kg"),
               ("D", "Low", 100, "£50 – £99.99 /kg"), ("E", "Poor", 1e9, "£100+ /kg")]),
    "cheese": dict(
        name="Cheese", file="cheese.json", ingredient="cheese", ing="cheese", ing_cap="Cheese", thing="cheddar blocks", one="block", nopct=True,
        limits=(100, 100), lede="Plain cheddar blocks, ranked by shelf price per kg. Every pack here is all cheese, so the sum is the price divided by the weight.",
        h1="Cheddar, ranked by price per kg",
        faq=[("Why is every pack 100% cheese?", "These are plain cheddar blocks whose ingredients are just cheese, so the sum is simply the shelf price per kg. It is the one fair way to compare a 350g block with a 750g one."),
             ("Why are there no grated or sliced packs?", "Grated and sliced cheese usually contains an anti-caking agent or other additives and doesn't state a cheese percentage on the pages we read, so we left it out rather than guess."),
             ("Does the strength matter?", "Mild, mature and extra mature are different products, but shops often charge the same for them. We list each one so you can see where the price follows the strength and where it doesn't."),
             ("Do offers change the grade?", "No. We rate on the regular shelf price. Current offers are shown on each product page.")],
        bands=[("A", "Excellent", 7.5, "Under £7.50 /kg"), ("B", "Good", 10, "£7.50 – £9.99 /kg"), ("C", "Fair", 12, "£10 – £11.99 /kg"),
               ("D", "Low", 14, "£12 – £13.99 /kg"), ("E", "Poor", 1e9, "£14+ /kg")]),
    "cereal": dict(
        name="Cereal", file="cereal.json", ingredient="wholegrain", ing="wholegrain", ing_cap="Wholegrain", thing="wholegrain cereals", one="box",
        limits=(20, 100),
        h1="Wholegrain breakfast cereal, ranked by the wholegrain you get",
        faq=[("What counts as wholegrain here?", "The wholegrain share the label gives, as a percentage of the cereal. Where the label gave only a wheat or wholewheat figure, we used that and say so on the product page."),
             ("Why are plain wheat biscuits missing?", "Most wheat biscuit packs are sold by the number of biscuits and the shop pages we read didn't give a weight in grams. We left them out rather than guess."),
             ("Why rate on wholegrain rather than price per kg?", "A cheap box with little wholegrain and an expensive one with a lot can cost the same per kg. Dividing by the wholegrain in the box shows what you pay for it."),
             ("Do offers change the grade?", "No. We rate on the regular shelf price. Current offers are shown on each product page.")],
        bands=[("A", "Excellent", 4, "Under £4 /kg"), ("B", "Good", 6, "£4 – £5.99 /kg"), ("C", "Fair", 8, "£6 – £7.99 /kg"),
               ("D", "Low", 10, "£8 – £9.99 /kg"), ("E", "Poor", 1e9, "£10+ /kg")]),
}


def load(slug):
    """The aisle's products as written in its data file, with the ingredient share under "pct"."""
    path = os.path.join(DATA, AISLES[slug]["file"])
    if not os.path.exists(path):
        return []
    rows = json.load(open(path))
    for x in rows:
        if "pct" not in x and "pork" in x:
            x["pct"] = x.pop("pork")
    return rows


def live():
    """Slugs of aisles with enough verified products to show."""
    return [s for s in AISLES if len(load(s)) >= MIN_LIVE]
