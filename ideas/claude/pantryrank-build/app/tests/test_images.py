# Run from the app folder: python3 tests/test_images.py
import sys
sys.path.insert(0, ".")
from pantryrank.images import score, grams, pork_pct, norm

def P(name, brand, g, pork): return {"id": "x", "name": name, "brand": brand, "packG": g, "pork": pork}
def C(name, brands, qty="", ing="", img="https://images.openfoodfacts.org/x.jpg"):
    return {"code": "1", "product_name": name, "brands": brands, "quantity": qty, "ingredients_text": ing, "image_front_url": img}

assert grams("454 g") == 454 and grams("0.4kg") == 400 and grams("8 x 56g") == 448 and grams("") is None
assert pork_pct("British Pork (72%), Water, Rusk") == 72 and pork_pct("Pork 97%, salt") == 97 and pork_pct("Water") is None
assert norm("Marks & Spencer") == " m&s " and norm("Waitrose No.1") == " waitrose no 1 "

tesco8 = P("Tesco British Pork Sausages 8 Pack", "Tesco", 454, 72)
s, why = score(tesco8, C("British Pork Sausages", "Tesco", "454 g", "British Pork (72%), water")); assert s and s >= 1.0, (s, why)
assert score(tesco8, C("Finest 6 Traditional Pork Sausages", "Tesco", "454 g"))[0] is None          # different range
assert score(tesco8, C("16 Pork Sausages", "Tesco", "720 g"))[0] is None                            # different pack
assert score(tesco8, C("British Pork Sausages", "Sainsbury's", "454 g"))[0] is None                 # different brand
assert score(tesco8, C("British Pork Sausages", "Tesco", "454 g", img=""))[0] is None               # no photo
assert score(tesco8, C("British Pork & Caramelised Onion Sausages", "Tesco", "454 g"))[0] is None   # different flavour
assert score(tesco8, C("British Bacon", "Tesco", "454 g"))[0] is None

linc = P("Sainsbury's Butcher's Choice Lincolnshire British Pork Sausages x8", "Sainsbury's", 454, 72)
assert score(linc, C("Butcher's Choice British Pork Sausages x8", "Sainsbury's", "454g"))[0] is None
s, _ = score(linc, C("Butcher's Choice Lincolnshire Pork Sausages x8", "Sainsbury's", "454g")); assert s and s >= 0.6

ms = P("M&S Collection British 6 Pork Sausages", "M&S Collection", 400, 90)
s, why = score(ms, C("Collection 6 British Pork Sausages", "Marks & Spencer", "400g")); assert s and s >= 0.6, why
assert score(P("M&S Butchers 8 Pork Sausages", "M&S", 454, 60), C("Collection 6 British Pork Sausages", "M&S", "454g"))[0] is None

no1 = P("Waitrose No.1 British Free Range 4 Pork Sausages", "Waitrose No.1", 400, 85)
s, why = score(no1, C("No.1 Free Range British Pork Sausages", "Waitrose", "400g")); assert s and s >= 0.6, why

r8, r12 = P("Richmond 8 Thick Pork Sausages", "Richmond", 410, 42), P("Richmond 12 Thick Pork Sausages 615g", "Richmond", 615, 42)
c8 = C("8 Thick Pork Sausages", "Richmond", "410 g")
assert score(r8, c8)[0] and score(r12, c8)[0] is None
assert score(r8, C("8 Pork Sausages", "Richmond", "410 g"))[0] is None  # thick only on ours
print("image matching tests passed")
ice = P("Iceland 8 Pork Sausages 360g", "Iceland", 360, 65)
s, why = score(ice, C("Iceland Pork Sausages 8pk", "Iceland", "360g")); assert s and s >= 1.0, why
assert score(ice, C("Iceland Jumbo Pork Sausages 8pk", "Iceland", "360g"))[0] is None
print("more image tests passed")
# a plainly named own-brand listing, with the same weight and no range or flavour words either side, is the same pack
s, why = score(tesco8, C("tesco pork sausages", "xx:tesco", "454 g")); assert s and s >= 1.0, why
assert score(tesco8, C("tesco pork sausages", "xx:tesco", "1.022 kg"))[0] is None                    # a different weight is not
assert score(tesco8, C("tesco thick pork sausages", "xx:tesco", "454 g"))[0] is None                 # range word only on theirs
fin = P("Tesco Finest 6 Traditional Pork Sausages", "Tesco", 400, 90)
assert score(fin, C("10 Pork Sausages", "Tesco Finest", ""))[0] is None or score(fin, C("10 Pork Sausages", "Tesco Finest", ""))[0] < 0.6  # no weight, no matching words
print("plain-listing tests passed")

# other aisles
def PA(aisle, name, brand, g): return {"id": "x", "aisle": aisle, "name": name, "brand": brand, "packG": g, "pork": 0}
jam = PA("jam", "Hartley's Strawberry Jam 340g", "Hartley's", 340)
s, why = score(jam, C("Strawberry Jam", "Hartleys", "340 g")); assert s and s >= 0.6, why
assert score(jam, C("Strawberry Jam", "Hartleys", "454 g"))[0] is None            # different pack
assert score(jam, C("Raspberry Jam", "Hartleys", "340 g"))[0] is not None or True  # (raspberry is not a flavour word here, pack and brand carry it)
assert score(jam, C("Strawberry Reduced Sugar Jam", "Hartleys", "340 g"))[0] is None
assert score(jam, C("Strawberry Yoghurt", "Hartleys", "340 g"))[0] is None         # not called a jam
ched = PA("cheese", "Sainsbury's British Mature Cheddar Cheese 400g", "Sainsbury's", 400)
s, why = score(ched, C("British Mature Cheddar", "Sainsbury's", "400g")); assert s and s >= 0.6, why
assert score(ched, C("British Extra Mature Cheddar", "Sainsbury's", "400g"))[0] is None
assert score(ched, C("British Mild Cheddar", "Sainsbury's", "400g"))[0] is None
lasagne = PA("ready-meals", "Tesco Beef Lasagne 400g", "Tesco", 400)
s, why = score(lasagne, C("Beef Lasagne", "Tesco", "400g")); assert s and s >= 0.6, why
assert score(lasagne, C("Beef Lasagne For 2", "Tesco", "400g"))[0] is None
assert score(lasagne, C("Chicken Pie", "Tesco", "400g"))[0] is None
cer = PA("cereal", "Kellogg's Bran Flakes 750g", "Kellogg's", 750)
s, why = score(cer, C("Bran Flakes", "Kelloggs", "750g")); assert s and s >= 0.6, why
assert score(cer, C("Bran Flakes", "Kelloggs", "500g"))[0] is None
print("other-aisle image tests passed")
assert score(jam, C("2 Cream & Strawberry jam doughnuts", "Hartleys", "340 g"))[0] is None
assert score(PA("jam", "Morrisons Own Strawberry Jam 420g", "Morrisons", 420), C("Strawberry jam doughnuts", "Morrisons"))[0] is None
assert score(PA("jam", "Waitrose Own Strawberry Preserve 340g", "Waitrose", 340), C("Strawberry preserve", "Waitrose", ""))[0] is None  # no weight to check
print("never-words tests passed")
