# The paid online course. Edit this file to change the course name, price text,
# outline and lessons, then rebuild the site (see README).
#
# The price shown here is only the text on the page. The amount students are
# actually charged is set by the Stripe Price whose ID is STRIPE_PRICE_ID in
# wrangler.toml. Keep the two in step.
#
# PLACEHOLDER CONTENT: everything below is a draft outline waiting for the
# final title, price and lessons.

COURSE = {
    "id": "fitness-foundations",  # must match COURSE_ID in wrangler.toml
    "title": "Physical Fitness Foundations",
    "subtitle": "A fully online, evidence-based course on building strength, endurance and mobility, from the SSRC team.",
    "price": "CA$ — (to be set)",
    "price_note": "One-time payment. Lifetime access to every lesson and update.",
    "level": "All levels",
    "duration": "6 modules · self-paced",
    "language": "English",
    "outcomes": [
        "Understand the components of physical fitness and how to test each one",
        "Design a safe, progressive weekly training plan",
        "Apply the latest research on strength, endurance and recovery",
        "Track progress and adjust training with simple, proven tools",
    ],
    "modules": [
        {"title": "Module 1: What fitness really is", "lessons": [
            {"slug": "m1-l1", "title": "The components of physical fitness", "video": "", "minutes": 0},
            {"slug": "m1-l2", "title": "Testing your starting point", "video": "", "minutes": 0},
        ]},
        {"title": "Module 2: Strength training", "lessons": [
            {"slug": "m2-l1", "title": "Principles of progressive overload", "video": "", "minutes": 0},
            {"slug": "m2-l2", "title": "Exercise technique fundamentals", "video": "", "minutes": 0},
        ]},
        {"title": "Module 3: Cardiorespiratory endurance", "lessons": [
            {"slug": "m3-l1", "title": "Aerobic base and intervals", "video": "", "minutes": 0},
        ]},
        {"title": "Module 4: Mobility and flexibility", "lessons": [
            {"slug": "m4-l1", "title": "Warm-up and mobility routines", "video": "", "minutes": 0},
        ]},
        {"title": "Module 5: Nutrition and recovery", "lessons": [
            {"slug": "m5-l1", "title": "Eating and sleeping for training", "video": "", "minutes": 0},
        ]},
        {"title": "Module 6: Your training plan", "lessons": [
            {"slug": "m6-l1", "title": "Putting it all together: a 12-week plan", "video": "", "minutes": 0},
        ]},
    ],
}
