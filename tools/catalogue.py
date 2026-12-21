"""Editorial content. Add verified names, alt text and details in product-details.json."""
CATEGORIES = [
    dict(slug="marble-handicrafts", singular="Marble handicraft", prefix="marble-handicraft", code="HC",
         name="Marble Handicrafts", short="Handicrafts", cover="floral-inlay.webp", cover_alt="Floral stone inlay design study",
         theme="Floral inlay & carved objects",
         intro="Carved objects and inlay work bring the detail of a temple carving to a smaller scale. At the Makrana workshop, coloured stone is set into marble to form floral and peacock motifs.",
         faqs=[
             ("What is marble inlay?", "Inlay, also called parchin work, sets shaped pieces of coloured stone into recesses in marble. The surface is finished so the pattern sits flush with the surrounding stone."),
             ("Can I commission a particular motif?", "Yes. Send a photograph or drawing, the intended use and your preferred size. SS Art Temple can discuss stone colours, carving and placement before quoting."),
             ("How should I clean an inlaid marble piece?", "Use a soft cloth and a pH-neutral cleaner intended for natural stone. Wipe up spills promptly and avoid abrasive pads or acidic cleaners.")]),
    dict(slug="marble-fountains", singular="Marble fountain", prefix="marble-fountain", code="FN",
         name="Marble Fountains", short="Fountains", cover="courtyard-fountain.webp", cover_alt="Tiered courtyard fountain design study",
         theme="Water features for courtyards",
         intro="A marble fountain is a carved stone water feature. For a garden or courtyard, the basin footprint, height of the tiers and space around the fountain shape the design.",
         faqs=[
             ("Can a marble fountain be used in a garden?", "Yes. SS Art Temple makes garden and courtyard water features. Share a site photograph and the available space so the workshop can discuss scale, base preparation and access."),
             ("What should I measure before requesting a fountain quote?", "Measure the installation area and the narrowest access point. Mention the water and power locations, and ask the workshop to confirm the pump arrangement and installation scope."),
             ("How do I care for a marble fountain?", "Remove leaves and debris regularly. Use a cleaner suitable for natural stone and follow the supplied pump instructions. Confirm care for the selected stone finish before installation.")]),
    dict(slug="marble-tulsi-pots", singular="Marble Tulsi pot", prefix="marble-tulsi-pot", code="TP",
         name="Marble Tulsi Pots", short="Tulsi Pots", cover="tulsi-study.svg", cover_alt="Botanical illustration of a Tulsi sprig",
         theme="Planters for the sacred basil",
         intro="A Tulsi pot is a planter for holy basil, often placed in a home courtyard or near a puja space. When choosing one in marble, consider the footprint, planting depth and how water will drain.",
         faqs=[
             ("What is a marble Tulsi pot?", "It is a stone planter used to grow Tulsi, or holy basil. The planter can stand on its own or be raised on a pedestal, depending on the design and available space."),
             ("What should I check for a balcony Tulsi planter?", "Measure the floor area and access route. Ask for the filled weight, drainage arrangement and base dimensions, and confirm that the intended location can support the planter."),
             ("How do I enquire about a Tulsi pot design?", "Send a design reference, the available width and your city to SS Art Temple on WhatsApp. Ask the workshop to confirm the shape, carving and drainage for your setting.")]),
    dict(slug="marble-mandirs", singular="Marble mandir", prefix="marble-mandir", code="MD",
         name="Marble Mandirs", short="Mandirs", cover="pillar-study.webp", cover_alt="Pillared marble shrine design study",
         theme="Temples for the home",
         intro="A home mandir is a shrine for daily worship. SS Art Temple carves mandirs in Makrana white marble, from compact shelf designs to pillared temples with carved arches and pierced jaali panels.",
         faqs=[
             ("Can a marble mandir be made to fit an alcove?", "Yes. Share the finished width, depth and height, the height of your idols and a photograph of the alcove. The workshop can suggest proportions and discuss the carving."),
             ("Which marble does SS Art Temple use for mandirs?", "The workshop primarily uses Makrana white marble. Confirm the grade, finish and any coloured stone inlay with the workshop for your chosen design."),
             ("How is a larger mandir delivered?", "Large pieces can travel in sections. Share your city, doorway measurements and floor level so the workshop can confirm packing, delivery and installation support in the quotation.")]),
]
GENERAL_FAQS = [
    ("Where is SS Art Temple based?", "The workshop is on Ghati Road, near Ganesh Colony, Makrana 341505, Rajasthan, India. It is open daily from 9 am to 9 pm."),
    ("Can I order a piece in a custom size?", "Yes. Share a reference photograph, the width, depth and height available, and the city where the piece will be placed. The workshop will discuss the design and prepare a quotation."),
    ("Does SS Art Temple deliver across India?", "Yes. The workshop arranges dispatch across India. Delivery charges, access requirements and installation support depend on the piece and destination. Confirm these with your quotation."),
    ("What determines the price and making time?", "Size, stone selection, carving detail and inlay affect the quotation and making time. Send the workshop a design reference for a piece-specific estimate."),
]

CATEGORIES += [
 dict(slug="marble-jaali", singular="Marble jaali railing", prefix="marble-jaali", code="JL", name="Marble Jaali (Railing)", short="Jaali", cover="jaali-study.webp", cover_alt="Marble lattice design study", theme="Light through carved stone", intro="Explore decorative marble jaali railings and pierced stone patterns for courtyards and interiors with SS Art Temple in Makrana, Rajasthan.", faqs=[("What is marble jaali?", "A pierced stone screen with decorative openings that allow light and air through."),("What should I consider for a railing?", "Confirm structural support, fixings and local safety requirements with a qualified installer.")]),
 dict(slug="wall-murals-cnc", singular="Marble wall mural", prefix="wall-mural", code="WM", name="Wall Murals & CNC Designs", short="Wall Murals", cover="floral-inlay.webp", cover_alt="Decorative stone design study", theme="Stories carved in stone", intro="Explore marble relief murals and CNC stone patterns for feature walls with SS Art Temple in Makrana, Rajasthan.", faqs=[("What is a marble relief mural?", "A stone panel with a raised or recessed carved motif."),("What is CNC stone carving?", "Computer-controlled machining that cuts precise patterns into stone. Confirm relief depth, finish and mounting with the workshop.")])
]
_order=["marble-mandirs","marble-fountains","marble-handicrafts","marble-tulsi-pots","marble-jaali","wall-murals-cnc"]
CATEGORIES.sort(key=lambda c:_order.index(c["slug"]))
_files=[
 ["m.jpeg","m0.jpeg"]+[f"m{i}.jpeg" for i in range(1,31)]+[f"e{i}.jpeg" for i in range(1,4)],
 [f"f{i}.jpeg" for i in range(1,11)],
 [f"h{i}.jpeg" for i in range(1,22)],
 [f"t{i}.jpeg" for i in range(1,5)],
 [f"c{i}.png" for i in range(1,6)],
 ["w1.png","w2.jpeg","w3.png","w4.png","w5.jpeg"]
]
_guides=[
 ("Sacred spaces and carved proportions","Consider idol height, worship access and the available width before choosing arches, columns and decorative jaali."),
 ("The art of flowing water","Basin proportions, tier height and water flow shape a fountain. Confirm pump access, drainage and a level base."),
 ("Detail on an intimate scale","Carved motifs, inlay and surface finishes bring natural stone into everyday spaces. Choose dimensions and finish for the intended setting."),
 ("A sacred place for Tulsi","Consider planting depth, drainage, sunlight and the filled weight when selecting a carved stone planter."),
 ("Light, pattern and proportion","Floral and geometric openwork creates changing shadows. Confirm stone thickness, structural support and installation requirements."),
 ("From motif to relief","Relief depth and directional lighting shape the appearance of a mural. Share wall dimensions and confirm panel weight and mounting.")
]
for c, files, guide in zip(CATEGORIES,_files,_guides):
    c["files"]=files
    c["guide"]=guide
