# The paid online course. Edit this file to change the course name, price text,
# outline and lessons, then rebuild the site (see README).
#
# The price shown here is only the text on the page. The amount students are
# actually charged is set by the Stripe Price whose ID is STRIPE_PRICE_ID in
# wrangler.toml. Keep the two in step.
#
# The earlier course (Evidence-Based Fitness Foundations) is parked in
# source/archive/fitness-foundations/ and is not on the site for now.
#
# DRAFT: price text still to confirm. More lessons are added as the scripts arrive.

def L(slug, title, minutes=0, video="", page=""):
    # page: a hand-built lesson under source/learn/, used instead of a generated page.
    return {"slug": slug, "title": title, "minutes": minutes, "video": video, "page": page}

COURSE = {
    "id": "professional-fitness-trainer",  # must match COURSE_ID in wrangler.toml
    "title": "Professional Fitness Trainer",
    "subtitle": "An advanced online course for fitness trainers. Animated lessons in English with subtitles and written notes in Arabic, English, French, Spanish or German, bilingual notes, references and assessments.",
    "price": "US$49",
    "price_note": "One-time payment. Lifetime access to every lesson and future updates.",
    "level": "Advanced",
    "duration": "Self-paced",
    "language": "EN video · 5 languages",
    "free_lesson": "pft/m3-p1.html",
    # TEMPORARY open preview: True links every lesson from the course page. Keep in step with OPEN_PREVIEW in wrangler.toml.
    "open_preview": True,
    "outcomes": [
        "Work within a trainer's scope of practice, refer when needed, and prepare the safety and paperwork before the first session",
        "Choose a business model, set prices, manage your client numbers and market your service honestly",
        "Tell health, wellness, physical activity, exercise and fitness apart, and explain the current activity guidelines to a client",
        "Choose the health-related and skill-related fitness components that serve a client's goal, and turn their barriers into a specific plan",
        "Find out what motivates a client, set goals with them, and help them build habits that last",
        "Build trust, ask open questions and listen, adjust a session on a stressful day, and recommend a specialist when needed",
        "Use anatomy and kinesiology to understand, select and coach exercises",
        "Describe body positions precisely with the anatomical position as the reference",
        "Analyse any exercise by its plane of motion and axis of rotation",
        "Name every basic joint movement, from flexion and extension to scapular, forearm, ankle and foot movements",
        "Tell an acute training response from a chronic adaptation, and screen clients before they start",
        "Use the standard directional terms: superior, inferior, anterior, posterior, medial, lateral, proximal, distal, superficial and deep",
        "Give clear general nutrition advice inside a trainer's scope of practice, and refer clients who need a doctor or a dietitian",
        "Read food labels, food groups and supplement claims critically, and support safe weight loss or muscle gain",
        "Set and progress the training dose for strength, muscle size, power and endurance, and explain when each adaptation appears",
        "Monitor external and internal load with simple questions, and plan breaks, maintenance and a safe return",
    ],
    "modules": [
        {"title": "Professional practice", "lessons": [
            L("pp-l1", page="pft/pp-p1.html", minutes=10, title="The personal training profession"),
            L("pp-l2", page="pft/pp-p2.html", minutes=10, title="Scope of practice and referral"),
            L("pp-l3", page="pft/pp-p3.html", minutes=10, title="Before the first session: safety and paperwork"),
            L("pp-l4", page="pft/pp-p4.html", minutes=10, title="Clients and training settings"),
            L("pp-l5", page="pft/pp-p5.html", minutes=10, title="Business models"),
            L("pp-l6", page="pft/pp-p6.html", minutes=10, title="Quality and ethics"),
            L("pp-l7", page="pft/pp-p7.html", minutes=10, title="Managing clients and pricing"),
            L("pp-l8", page="pft/pp-p8.html", minutes=10, title="Marketing and building your business"),
        ]},
        {"title": "Health and fitness concepts", "lessons": [
            L("hf-l1", page="pft/hf-p1.html", minutes=10, title="Key concepts"),
            L("hf-l2", page="pft/hf-p2.html", minutes=10, title="Understanding health"),
            L("hf-l3", page="pft/hf-p3.html", minutes=10, title="Understanding wellness"),
            L("hf-l4", page="pft/hf-p4.html", minutes=10, title="Benefits of physical activity"),
            L("hf-l5", page="pft/hf-p5.html", minutes=10, title="Physical activity guidelines"),
            L("hf-l6", page="pft/hf-p6.html", minutes=10, title="Health-related fitness components"),
            L("hf-l7", page="pft/hf-p7.html", minutes=10, title="Skill-related fitness components"),
            L("hf-l8", page="pft/hf-p8.html", minutes=10, title="From concept to plan: barriers and motivation"),
        ]},
        {"title": "Psychosocial aspects of health and fitness", "lessons": [
            L("ps-l1", page="pft/ps-p1.html", minutes=10, title="Why we exercise: understanding motivation"),
            L("ps-l2", page="pft/ps-p2.html", minutes=10, title="Motivation tools for trainers"),
            L("ps-l3", page="pft/ps-p3.html", minutes=10, title="What shapes health behavior?"),
            L("ps-l4", page="pft/ps-p4.html", minutes=10, title="Stages of change"),
            L("ps-l5", page="pft/ps-p5.html", minutes=10, title="Goal setting"),
            L("ps-l6", page="pft/ps-p6.html", minutes=10, title="Rapport and communication"),
            L("ps-l7", page="pft/ps-p7.html", minutes=10, title="Stress and exercise"),
            L("ps-l8", page="pft/ps-p8.html", minutes=10, title="From motivation to habit"),
        ]},
        {"title": "Anatomy and kinesiology", "lessons": [
            L("pft-l1", page="pft/m3-p1.html", minutes=7, title="Introduction to anatomy and kinesiology"),
            L("pft-l2", page="pft/m3-p2.html", minutes=8, title="Anatomical position and directional terms"),
            L("pft-l3", page="pft/m3-p3.html", minutes=8, title="Planes of motion and axes of rotation"),
            L("pft-l4", page="pft/m3-p4.html", minutes=10, title="Joint movements"),
            L("pft-l5", page="pft/m3-p5.html", minutes=10, title="Skeletal system and joints"),
            L("pft-l6", page="pft/m3-p6.html", minutes=9, title="Muscular system and movement production"),
            L("pft-l7", page="pft/m3-p7.html", minutes=8, title="Functional anatomy of the upper limb"),
            L("pft-l8", page="pft/m3-p8.html", minutes=10, title="Functional anatomy of the lower limb"),
            L("pft-l9", page="pft/m3-p9.html", minutes=8, title="The spine and trunk muscles"),
            L("pft-l10", page="pft/m3-p10.html", minutes=8, title="Levers in human movement"),
            L("pft-l11", page="pft/m3-p11.html", minutes=9, title="Applying it: analysing the squat"),
        ]},
        {"title": "Exercise physiology", "lessons": [
            L("ep-l1", page="pft/ep-p1.html", minutes=8, title="Introduction to exercise physiology"),
            L("ep-l2", page="pft/ep-p2.html", minutes=10, title="The heart and circulation"),
            L("ep-l3", page="pft/ep-p3.html", minutes=10, title="Heart response to exercise and VO₂max"),
            L("ep-l4", page="pft/ep-p4.html", minutes=9, title="The respiratory system during exercise"),
            L("ep-l5", page="pft/ep-p5.html", minutes=9, title="Energy systems"),
            L("ep-l6", page="pft/ep-p6.html", minutes=9, title="Oxygen, lactate and fuel use"),
            L("ep-l7", page="pft/ep-p7.html", minutes=9, title="Measuring exercise intensity"),
            L("ep-l8", page="pft/ep-p8.html", minutes=10, title="Muscle: contraction and force"),
            L("ep-l9", page="pft/ep-p9.html", minutes=9, title="Neural control and hormones"),
            L("ep-l10", page="pft/ep-p10.html", minutes=9, title="Training principles and adaptations"),
            L("ep-l11", page="pft/ep-p11.html", minutes=9, title="Recovery, overtraining and heat"),
            L("ep-l12", page="pft/ep-p12.html", minutes=10, title="Age, sex and putting it all together"),
        ]},
        {"title": "Nutrition", "lessons": [
            L("nu-l1", page="pft/nu-p1.html", minutes=10, title="Nutrition and the trainer's role"),
            L("nu-l2", page="pft/nu-p2.html", minutes=10, title="Energy balance"),
            L("nu-l3", page="pft/nu-p3.html", minutes=10, title="Carbohydrates"),
            L("nu-l4", page="pft/nu-p4.html", minutes=10, title="Protein"),
            L("nu-l5", page="pft/nu-p5.html", minutes=10, title="Fats"),
            L("nu-l6", page="pft/nu-p6.html", minutes=10, title="Vitamins and minerals"),
            L("nu-l7", page="pft/nu-p7.html", minutes=10, title="Healthy eating patterns"),
            L("nu-l8", page="pft/nu-p8.html", minutes=10, title="Fluids and food around training"),
            L("nu-l9", page="pft/nu-p9.html", minutes=10, title="Supplements, caffeine and tobacco"),
            L("nu-l10", page="pft/nu-p10.html", minutes=10, title="Managing weight safely"),
        ]},
        {"title": "Training adaptations", "lessons": [
            L("ta-l1", page="pft/ta-p1.html", minutes=10, title="How the body adapts"),
            L("ta-l2", page="pft/ta-p2.html", minutes=10, title="Fitness, fatigue and recovery"),
            L("ta-l3", page="pft/ta-p3.html", minutes=10, title="Specificity and individuality"),
            L("ta-l4", page="pft/ta-p4.html", minutes=10, title="Progressive overload and consistency"),
            L("ta-l5", page="pft/ta-p5.html", minutes=10, title="External and internal load"),
            L("ta-l6", page="pft/ta-p6.html", minutes=10, title="Nerve and muscle adaptations"),
            L("ta-l7", page="pft/ta-p7.html", minutes=10, title="Training dose by goal"),
            L("ta-l8", page="pft/ta-p8.html", minutes=10, title="Bones and tendons"),
            L("ta-l9", page="pft/ta-p9.html", minutes=10, title="Aerobic training adaptations"),
            L("ta-l10", page="pft/ta-p10.html", minutes=10, title="Stopping, maintaining and monitoring"),
        ]},
    ],
}
