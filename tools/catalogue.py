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

# Editorial guides are written for each craft, not for individual unverified models.
# Each chapter is separated by catalogue photography in the rendered page.
CRAFT_STORIES = {
    "marble-mandirs": [
        ("The devotion behind a marble mandir",
         "A mandir is more than a decorative object: it is the centre of daily worship. In traditional Indian homes, a white marble temple creates a dedicated place for prayer, lamps and offerings. The quiet colour of the stone allows the form of the shrine, the idols and the carved details to come forward. Whether the setting is a compact apartment or a generous puja room, the design should suit the rituals of the household and the scale of the space.",
         "At SS Art Temple in Makrana, Rajasthan, temple craftsmanship is part of our family's stoneworking heritage dating to 1962. An enquiry begins with the worship space and the architectural style the family has in mind. A balanced mandir brings the plinth, pillars, arch and canopy together as one composition, so every carved element has a purpose."),
        ("From a drawing to the finest carving",
         "Marble temple craftsmanship depends on proportion, depth and finishing. A carved pillar may combine a fluted shaft with a lotus or floral capital; an arch can frame the sanctum with a more elaborate silhouette. Pierced jaali panels create an interplay of light and shadow while detailed relief gives depth to the surface. The choice of white marble, its natural markings and finish should be considered alongside the design.",
         "A bespoke commission can incorporate preferred motifs, practical storage and the dimensions needed for the idols. Discuss the drawing, marble selection and carving depth with the workshop before fabrication. The details that are easy to overlook in a small photograph, such as the underside of a cornice or a clean transition between two carved surfaces, are what make a temple feel coherent in person."),
        ("Commissioning a mandir for your home",
         "Measure the finished width, height and depth of the intended location, including space for doors, offerings and comfortable worship. Share an image of the room, idol dimensions and the floor level with the workshop. If you want steps, a platform, drawers or a back panel, explain those requirements before the design is finalised. The available access route is especially important for heavier pieces.",
         "Select the designs that inspire you and add them to your enquiry cart. SS Art Temple can discuss dimensions, design changes, stone choice, packing, delivery and any installation needs with you directly. Price and making time depend on the chosen commission rather than a single fixed catalogue price.")
    ],
    "marble-fountains": [
        ("The timeless presence of water and stone",
         "A marble fountain brings movement, reflection and the sound of water into a garden, courtyard or entrance. In heritage architecture, a central fountain often creates a visual focal point and encourages the surrounding spaces to feel calm and connected. The shape of the basin, the number of tiers and the proportions of the supporting pedestal all affect how the piece looks when viewed from different directions.",
         "At SS Art Temple, our Makrana stoneworking heritage informs the way we approach decorative water features. A fountain can be considered as a sculptural composition first, with a carefully balanced outline, followed by the practical design of the water system. A compact courtyard feature and a grand garden fountain call for different proportions."),
        ("Sculptural detail and a balanced silhouette",
         "Carved bowls, scalloped rims, lotus-inspired forms and ornamental bases are ways of giving a marble fountain a distinct character. Surface texture catches the light, while smooth basins and rounded transitions create a quieter appearance. The finish and stone selection should suit the installation environment, especially where the fountain will be exposed to changing weather and continuous water.",
         "Before commissioning, discuss the proposed basin size, water outlets, pump compartment and the desired character of the flow. The workshop can review a reference photograph and the intended location. Any electrical or plumbing installation, drainage arrangements and maintenance access should be agreed with the appropriate installers."),
        ("Choosing the right courtyard or garden fountain",
         "Start with the space available around the fountain, including walkways, seating and any existing landscaping. Mark the footprint and height you prefer, then check the water and power supply, drainage, access for moving the stone and the supporting base. A fountain near a wall may need a different viewing arrangement from one placed at the centre of a courtyard.",
         "For care, keep the basin free from leaves and debris and use products suitable for the stone finish. Ask about water treatment and pump maintenance before installation. Add your preferred fountain designs to the enquiry cart and share your site details with SS Art Temple in Makrana for a quotation suited to your project.")
    ],
    "marble-handicrafts": [
        ("The elegance of stone in everyday spaces",
         "Marble handicrafts bring the language of architectural carving into the scale of everyday objects. A decorative piece may become part of an entrance console, a puja corner, a living room or a curated display. The natural colour and variation of stone lend each design character, while the silhouette, carving and finish determine how it relates to the surrounding interior.",
         "The SS Art Temple family workshop in Makrana has a legacy of marble carving and inlay since 1962. This heritage is visible in the attention given to motifs, curved surfaces and small ornamental details. For a decorative commission, the starting point can be a traditional motif, an existing reference or a specific place in the home."),
        ("Carving, inlay and the language of detail",
         "Relief carving creates depth by changing the level of the stone surface. Incised lines can define a petal or a geometric pattern, while rounded forms create a more sculptural effect. In parchin or stone inlay work, shaped pieces of coloured stone are fitted into prepared recesses to create a decorative motif. These approaches have different visual effects and should be chosen according to the piece.",
         "When reviewing marble handicrafts, notice the transitions between carved shapes, the definition of fine edges and the relationship between detail and empty space. A successful design does not need to be densely ornamented. The stone itself, the motif and the overall proportion can work together to make a piece distinctive."),
        ("A personalised decorative commission",
         "Choose a piece with the intended display space in mind. A console object needs an appropriate footprint, while a decorative article in a ritual setting may have specific requirements. Consider weight, finish, stability, care and whether you would like a particular pattern or colour scheme. Avoid acidic cleaners and abrasive materials on polished marble.",
         "Save the designs you like in your cart and tell the workshop about the dimensions, placement and occasion. SS Art Temple can discuss the available design options, materials and quotation with you. Actual stone markings and hand-finished details may vary, so confirm the selected design and finish before placing an order.")
    ],
    "marble-tulsi-pots": [
        ("A sacred place for Tulsi",
         "Tulsi is a sacred basil plant commonly grown in Indian households. A marble Tulsi pot gives the plant a dedicated setting, whether in a courtyard, near a puja area or on a terrace. The planter becomes part of the home's devotional architecture, and its height, shape and decorative detailing can be chosen to complement the surrounding space.",
         "SS Art Temple brings the tradition of Makrana stone carving to the design of these planters. A pedestal form emphasises the vertical silhouette, while a lower planter can sit quietly within a courtyard arrangement. Carved borders, floral motifs and moulded bases lend character without distracting from the plant itself."),
        ("Form, carving and practical planting",
         "The decorative exterior and the functional planting cavity should be considered together. The width and depth of the pot affect the planting arrangement; the base and pedestal affect its appearance and stability. Natural stone surfaces can be finished to emphasise their colour and carved detail, depending on the design selected.",
         "For a custom Tulsi planter, discuss the planting depth, drainage provision and access for cleaning with the workshop. If the piece is going on a balcony or upper floor, establish the filled weight and the suitability of the supporting surface. A suitable drainage arrangement helps avoid water collecting around the base."),
        ("Selecting a planter for your home",
         "Measure the proposed location and consider sunlight, watering access and the space needed around the planter for daily rituals. Share photographs of the area and the designs you prefer. The workshop can discuss the chosen proportions, stone finish and delivery options based on your requirements.",
         "Clean the stone with a soft cloth and suitable stone-care products, and follow the planting and drainage advice for the chosen pot. Use the enquiry cart to save your favourite references, then provide your location and preferred size to SS Art Temple in Makrana, Rajasthan.")
    ],
    "marble-jaali": [
        ("The art of light through stone",
         "A marble jaali is an ornamental pierced stone screen. Its openwork pattern allows light to pass through and casts shadows that change with the direction of daylight. In Indian architectural traditions, jaali screens can create a sense of enclosure while preserving a relationship between interior and exterior spaces. Floral, geometric and interlaced patterns offer very different visual effects.",
         "In a railing or architectural screen, the carved panel sits within a wider composition of posts, borders and supporting elements. SS Art Temple's Makrana stoneworking heritage provides the setting for our discussion of these details. The pattern should suit the architecture around it, whether the project takes inspiration from heritage buildings or from cleaner contemporary forms."),
        ("Precision, pattern and material",
         "A well-considered jaali design has a clear rhythm. Repeated motifs need to read evenly across the panel, including where the pattern meets its border. The thickness of the carved stone, the size of openings and the finishing of edges affect both the visual character and how the panel can be fabricated. Natural marble markings can also influence the selection and orientation of individual pieces.",
         "Different carving and machining approaches may be appropriate for different patterns. Discuss the source drawing, dimensions, stone, finish and proposed assembly before work begins. A decorative openwork reference is not automatically a structurally suitable railing; safety barriers require qualified design, appropriate supports and compliant installation."),
        ("Commissioning an architectural jaali",
         "For an architectural project, share the opening dimensions, elevations, photographs and proposed placement. Tell the workshop if the panel will be indoors, outdoors, or part of a staircase or terrace. An installer or structural professional should confirm loads, fixings, required heights and other applicable safety requirements before fabrication.",
         "Select the visual references you prefer and add them to your enquiry cart. Discuss the proposed pattern, panel proportions, stone selection and project location with SS Art Temple in Makrana. A project-specific quotation can then reflect the actual dimensions, carving and delivery requirements.")
    ],
    "wall-murals-cnc": [
        ("Stories expressed through marble relief",
         "A marble wall mural is a sculpted stone artwork designed for a wall. Relief carving allows forms to emerge above a surrounding background or recede into it, creating a sense of depth without requiring a freestanding sculpture. Devotional compositions, botanical motifs, traditional architectural ornament and geometric patterns can each create a different atmosphere within an interior.",
         "The character of a mural depends on the composition as much as on its individual details. Viewed across a room, the main forms should remain clear; viewed closely, carved textures, curves and transitions can reveal finer detail. SS Art Temple's stoneworking heritage in Makrana informs this emphasis on both the overall form and the quality of the finish."),
        ("CNC design and the sculptural finish",
         "CNC refers to computer numerical control, a machining method that can reproduce a digital pattern in stone. It can be used for repeated geometric patterns, recessed designs and complex relief forms. Relief, however, describes the shape of the artwork, not the technique used to make it. A particular design may require machining, hand carving, finishing or a combination of methods.",
         "When planning a marble feature wall, consider how depth, surface texture and lighting interact. Grazing light from the side can accentuate raised details, while softer light can bring the wider composition into focus. Discuss the intended artwork, dimensions, material and finish with the workshop so the production approach can be matched to the design."),
        ("Planning a custom stone feature wall",
         "Provide the finished wall dimensions, images of the room, proposed lighting and a reference for the artwork. Consider viewing distance, panel weight, the position of joints and access for installation. Heavy stone panels need a suitable support and fixing system designed for the actual wall; the decorative reference alone cannot determine how the piece should be mounted.",
         "Explore mural and CNC design references in the gallery, save the ones that suit your vision and send your requirements through the enquiry cart. The workshop can discuss the scale, pattern, finish, delivery and installation needs for the project. Ask for a quotation based on the final drawing and specifications.")
    ],
}
EXTERIOR_STORY = (
    "Exterior Marble Mandirs",
    "An exterior marble mandir can give a garden, courtyard or temple precinct its own dedicated worship space. Unlike a small indoor shrine, an outdoor temple must be considered in relation to its foundation, access route, surrounding landscape and exposure to the elements. The proportions of the platform, entrance, carved columns, roofing elements and sanctum should be reviewed alongside the practical requirements of use.",
    "For an outdoor commission, share site drawings, the intended scale, photographs and the available access with SS Art Temple. Foundation, drainage, weather exposure, structural support, assembly and installation should be reviewed for the individual project. Explore the exterior references below and add your preferred designs to the enquiry cart."
)
for category in CATEGORIES:
    category["stories"] = CRAFT_STORIES[category["slug"]]
    category["faqs"] += [
        ("How can I request a quotation for " + category["short"].lower() + "?",
         "Add the designs you like to your cart, complete the enquiry form and send the selection to the SS Art Temple WhatsApp number. The workshop will discuss your requirements, dimensions, pricing and delivery before confirming an order."),
        ("Where is the SS Art Temple workshop?",
         "SS Art Temple is based on Ghati Road, near Ganesh Colony, Makrana 341505, Rajasthan, India. The family workshop dates to 1962. Call or WhatsApp +91 63757 55651 to discuss a stonework commission.")
    ]
