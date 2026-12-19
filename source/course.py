# The paid online course. Edit this file to change the course name, price text,
# outline and lessons, then rebuild the site (see README).
#
# The price shown here is only the text on the page. The amount students are
# actually charged is set by the Stripe Price whose ID is STRIPE_PRICE_ID in
# wrangler.toml. Keep the two in step.
#
# DRAFT v1: proposed title, price and outline, waiting for approval.

def L(slug, title, minutes=0, video="", page=""):
    # page: a hand-built lesson under source/learn/, used instead of a generated page.
    return {"slug": slug, "title": title, "minutes": minutes, "video": video, "page": page}

COURSE = {
    "id": "fitness-foundations",  # must match COURSE_ID in wrangler.toml
    "title": "Evidence-Based Fitness Foundations",
    "subtitle": "A fully online, self-paced course that teaches you how to build strength, endurance and mobility the way the research says works, then gives you a 12-week plan to do it.",
    "price": "US$49",
    "price_note": "One-time payment. Lifetime access to every lesson, the 12-week plan and future updates.",
    "level": "Beginner to intermediate",
    "duration": "6 modules · 24 short lessons",
    "language": "Arabic, English subtitles",
    "outcomes": [
        "Understand the five components of physical fitness and test your own starting point at home",
        "Train for strength with progressive overload and safe technique on the key movement patterns",
        "Build aerobic fitness with zone 2 work and simple interval sessions",
        "Warm up, improve mobility and recover well with sleep and nutrition",
        "Follow a ready-made 12-week plan and adjust it as you progress",
    ],
    "modules": [
        {"title": "Module 1: Fitness, explained by science", "lessons": [
            L("m1-l1", page="module-1/m1-l1.html", title="What physical fitness really means: the five components"),
            L("m1-l2", page="module-1/m1-l2.html", title="How the body adapts to training"),
            L("m1-l3", page="module-1/m1-l3.html", title="Fitness myths the research has disproved"),
            L("m1-l4", page="module-1/m1-l4.html", title="Test your starting point at home"),
        ]},
        {"title": "Module 2: Strength training", "lessons": [
            L("m2-l1", page="module-2/m2-l1.html", title="Progressive overload: the one rule that matters most"),
            L("m2-l2", page="module-2/m2-l2.html", title="The six movement patterns: squat, hinge, push, pull, lunge, carry"),
            L("m2-l3", page="module-2/m2-l3.html", title="Sets, reps and effort: how hard to train"),
            L("m2-l4", page="module-2/m2-l4.html", title="Training at home or in the gym"),
            L("m2-l5", page="module-2/m2-l5.html", title="Strength sessions for beginners, step by step"),
        ]},
        {"title": "Module 3: Cardio and endurance", "lessons": [
            L("m3-l1", "Heart-rate zones made simple"),
            L("m3-l2", "Zone 2: building your aerobic base"),
            L("m3-l3", "HIIT and intervals: when and how"),
            L("m3-l4", "Combining cardio and strength without losing gains"),
        ]},
        {"title": "Module 4: Mobility and injury prevention", "lessons": [
            L("m4-l1", "A 10-minute warm-up that works"),
            L("m4-l2", "Mobility and flexibility: what helps and what doesn't"),
            L("m4-l3", "Avoiding the most common training injuries"),
        ]},
        {"title": "Module 5: Nutrition and recovery", "lessons": [
            L("m5-l1", "Protein, carbs and fats for training"),
            L("m5-l2", "Hydration and supplements worth considering"),
            L("m5-l3", "Sleep and recovery"),
            L("m5-l4", "Muscle soreness: what to do about it"),
        ]},
        {"title": "Module 6: Your 12-week plan", "lessons": [
            L("m6-l1", "How the 12-week plan works"),
            L("m6-l2", "Tracking progress and adjusting your training"),
            L("m6-l3", "Retest and set your next goal"),
            L("m6-l4", "Staying consistent for the long term"),
        ]},
    ],
}
