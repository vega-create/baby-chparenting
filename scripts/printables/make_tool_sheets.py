#!/usr/bin/env python3
"""Fridge charts that go with four tools. Usage: python3 scripts/printables/make_tool_sheets.py"""
import os
from sheetkit import Sheet, preview, S, B
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SITE, MAIN, TINT = "baby.chparenting.com", "#1d4ed8", "#eef4ff"
N = "Free printable. Not medical advice; your pediatrician's plan comes first."
D, I = f"{R}/public/downloads", f"{R}/public/images/downloads"
AAP_FEED = ("American Academy of Pediatrics, HealthyChildren.org: Amount and Schedule of Baby Formula Feedings", "https://www.healthychildren.org/English/ages-stages/baby/formula-feeding/Pages/Amount-and-Schedule-of-Formula-Feedings.aspx")

# ---------- 1. Formula feeding chart ----------
pdf = f"{D}/formula-feeding-chart.pdf"
s = Sheet(pdf, "Formula Feeding Chart by Weight and Age", SITE, MAIN, TINT)
s.head("Formula Feeding Chart", "A starting point for formula-fed babies in the first year. Hunger and fullness cues come first: some days your baby will want more, some days less.")
s.section("By weight: about 2.5 oz of formula per pound of body weight in 24 hours")
rows = []
for lb in range(6, 14):
    oz = min(lb * 2.5, 32); top = lb * 2.5 >= 32
    rows.append([f"{lb} lb" + (" or more" if top else ""), f"{lb * 0.4536:.1f} kg", f"{oz:g} oz" + ("  (upper limit)" if top else ""), ("960 ml" if top else f"{round(oz * 29.57 / 10) * 10} ml"), f"{oz / 8:.1f} oz", f"{oz / 6:.1f} oz"])
s.table([("Baby's weight", 12), ("In kg", 10), ("Formula in 24 hours", 22), ("In ml", 12), ("Per bottle,\n8 feeds a day", 16), ("Per bottle,\n6 feeds a day", 16)], rows, h=15.5, head_h=24)
s.section("By age: what the American Academy of Pediatrics describes")
s.table([("Age", 22), ("Per feed", 30), ("How often", 40)],
        [["First week", "no more than about 1 to 2 oz (30 to 60 ml)", "on demand, whenever baby shows hunger"],
         ["End of the first month", "at least 3 to 4 oz (up to 120 ml)", "about every 3 to 4 hours"],
         ["By 6 months", "6 to 8 oz (180 to 240 ml)", "4 or 5 feedings in 24 hours"]], h=16.5)
s.note("Good to know", "A baby should usually drink no more than an average of about 32 oz (960 ml) of formula in 24 hours. In the first few weeks, if your baby sleeps longer than 4 to 5 hours and starts missing feedings, wake them and offer a bottle. If your baby consistently seems to want more or less than the amounts on this chart, talk with your pediatrician.")
s.para("Per-bottle columns are the 24-hour amount divided by the number of feeds. Every number on this page comes from the source below.", 8.6, s.soft); s.gap(5)
s.sources([AAP_FEED]); s.end(1, N); s.save(); preview(pdf, f"{I}/formula-feeding-chart.jpg")

# ---------- 2. Fever temperature chart ----------
pdf = f"{D}/baby-fever-temperature-chart.pdf"
s = Sheet(pdf, "Baby Fever Temperature Chart: Fahrenheit and Celsius", SITE, MAIN, TINT)
s.head("Baby Fever Temperature Chart", "Fahrenheit and Celsius side by side, with the fever line marked. For a baby under 3 months, every reading at or above the fever line means call now.")
fs = [97.0 + 0.2 * i for i in range(0, 46)]          # 97.0 to 106.0
def zone(f): return "Not a fever" if f < 100.4 else ("Fever" if f < 104.05 else "Above 104 °F (40 °C)")
cells = [[f"{f:.1f} °F", f"{(f - 32) * 5 / 9:.1f} °C", zone(f)] for f in fs]
half = 23; top = s.y; gap = 14; colw = (s.w - gap) / 2
for side in range(2):
    x0 = s.M + side * (colw + gap); y = top
    s.c.setFillColor(s.main); s.c.rect(x0, y - 17, colw, 17, stroke=0, fill=1)
    from reportlab.lib.colors import white, HexColor
    for lab, dx in (("Fahrenheit", 6), ("Celsius", colw * .34), ("What it means", colw * .6)): s.text(x0 + dx, y - 11.5, lab, B, 8, white)
    y -= 17
    for r in cells[side * half:(side + 1) * half]:
        f = float(r[0].split()[0])
        if f > 104.05: s.c.setFillColor(HexColor("#fbe0e6")); s.c.rect(x0, y - 15, colw, 15, stroke=0, fill=1)
        elif f >= 100.4: s.c.setFillColor(HexColor("#fbeed5")); s.c.rect(x0, y - 15, colw, 15, stroke=0, fill=1)
        bold = abs(f - 100.4) < .01
        s.text(x0 + 6, y - 10.5, r[0], B if bold else S, 9); s.text(x0 + colw * .34, y - 10.5, r[1], B if bold else S, 9)
        s.text(x0 + colw * .6, y - 10.5, "Fever line (38.0 °C)" if bold else r[2], B if bold else S, 8.4)
        s.c.setStrokeColor(s.line); s.c.setLineWidth(.6); s.c.line(x0, y - 15, x0 + colw, y - 15); y -= 15
s.y = top - 17 - half * 15 - 12
s.section("When to call the pediatrician")
s.para("Call right away if your child has a fever and:", 9.1, font=B); s.gap(2)
s.checks(["Is younger than 3 months (12 weeks) with a temperature of 100.4 °F (38.0 °C) or higher.",
          "Has a temperature that rises above 104 °F (40 °C) repeatedly, at any age.",
          "Looks very ill, is unusually drowsy or very fussy, or has been in a very hot place such as an overheated car.",
          "Has a stiff neck, severe headache, severe sore throat or ear pain, trouble breathing, an unexplained rash, repeated vomiting or diarrhea, or has had a seizure.",
          "Has immune system or heart problems, or takes steroids or other medicines that affect the immune system."], 9, 2.5)
s.para("Also call if:", 9.1, font=B); s.gap(2)
s.checks(["Your child still acts sick once the fever is brought down, or seems to be getting worse.",
          "The fever lasts more than 24 hours in a child younger than 2 years, or more than 3 days in a child 2 or older."], 9, 2.5)
s.para("A fever is usually 100.4 °F (38 °C) or higher. Rectal readings are the most accurate, especially for babies under 3 months; forehead readings are next.", 8.7, s.soft); s.gap(4)
s.sources([("American Academy of Pediatrics, HealthyChildren.org: Fever, When to Call the Pediatrician", "https://www.healthychildren.org/English/health-issues/conditions/fever/Pages/When-to-Call-the-Pediatrician.aspx"),
           ("American Academy of Pediatrics, HealthyChildren.org: How to Take a Child's Temperature", "https://www.healthychildren.org/English/health-issues/conditions/fever/Pages/How-to-Take-a-Childs-Temperature.aspx")])
s.end(1, N); s.save(); preview(pdf, f"{I}/baby-fever-temperature-chart.jpg")

# ---------- 3. Baby age chart ----------
pdf = f"{D}/baby-age-chart-weeks-to-months.pdf"
s = Sheet(pdf, "Baby Age Chart: Weeks to Months", SITE, MAIN, TINT)
s.head("Baby Age Chart: Weeks to Months", "How many months is a 10-week-old? Find the week, read across. One month is counted as 4.345 weeks (365.25 days divided by 12).")
def months(w):
    m = w / 4.345; whole = int(m + 1e-9); extra = round((m - whole) * 4.345)
    if extra >= 4: whole, extra = whole + 1, 0
    return (f"{whole} month{'s' if whole != 1 else ''}" if whole else "Under 1 month") + (f", {extra} week{'s' if extra != 1 else ''}" if extra and whole else "")
top = s.y; gap = 12; colw = (s.w - 2 * gap) / 3; per = 18
for col in range(3):
    x0 = s.M + col * (colw + gap); y = top
    s.c.setFillColor(s.main); s.c.rect(x0, y - 17, colw, 17, stroke=0, fill=1)
    s.text(x0 + 6, y - 11.5, "Weeks old", B, 8, white); s.text(x0 + colw * .38, y - 11.5, "Age in months", B, 8, white); y -= 17
    for i in range(per):
        w = col * per + i + 1
        if w > 52: break
        if i % 2: s.c.setFillColor(s.tint); s.c.rect(x0, y - 15.5, colw, 15.5, stroke=0, fill=1)
        s.text(x0 + 6, y - 11, f"{w} week{'s' if w != 1 else ''}", B, 9); s.text(x0 + colw * .38, y - 11, months(w), S, 9)
        s.c.setStrokeColor(s.line); s.c.setLineWidth(.6); s.c.line(x0, y - 15.5, x0 + colw, y - 15.5); y -= 15.5
s.y = top - 17 - per * 15.5 - 14
s.section("Born early? Work out the adjusted age")
s.para("Adjusted (corrected) age = actual age minus the number of weeks your baby was born before 40 weeks. A baby born at 34 weeks who is now 16 weeks old has an adjusted age of 10 weeks. Pediatricians usually use adjusted age for milestones until about age 2.", 9.3); s.gap(8)
s.fields(("Baby's birth date", 3), ("Due date", 3), ("Weeks early (40 minus weeks at birth)", 4)); s.gap(8)
s.table([("Date", 14), ("Actual age", 16), ("Adjusted age", 16), ("Weight", 12), ("Length", 12), ("What's new this month", 40)], 7, h=20)
s.sources([("American Academy of Pediatrics, HealthyChildren.org: Corrected Age for Preemies", "https://www.healthychildren.org/English/ages-stages/baby/preemie/Pages/Corrected-Age-For-Preemies.aspx")])
s.end(1, N); s.save(); preview(pdf, f"{I}/baby-age-chart-weeks-to-months.jpg")

# ---------- 4. Monthly baby budget tracker ----------
pdf = f"{D}/baby-monthly-budget-tracker.pdf"
s = Sheet(pdf, "Monthly Baby Budget Tracker", SITE, MAIN, TINT)
NB = "Free printable from baby.chparenting.com."
s.head("Monthly Baby Budget Tracker", "One page per month. Write your plan in the first column, then fill in what you actually spent each week.")
s.fields(("Month", 3), ("Baby's age", 2), ("Monthly budget for baby  $", 3)); s.gap(9)
cats = ["Formula or pumping supplies", "Diapers", "Wipes and diaper cream", "Baby food and snacks", "Clothes and shoes", "Childcare or babysitter", "Doctor, medicine, copays", "Gear and furniture", "Toys and books", "Classes and outings", "", "", ""]
s.table([("Category", 30), ("Plan", 11), ("Week 1", 11), ("Week 2", 11), ("Week 3", 11), ("Week 4", 11), ("Week 5", 11), ("Total\nspent", 12), ("Over or\nunder", 12)],
        [[c] + [""] * 8 for c in cats] + [["Month total"] + [""] * 8], h=24, head_h=24)
s.section("Formula and diapers: know your real numbers")
s.fields(("Formula: price per can  $", 3), ("Days one can lasts", 3), ("Cost per day  $", 3), ("Cost per month  $", 3))
s.fields(("Diapers: price per box  $", 3), ("Diapers in the box", 3), ("Cost per diaper  $", 3), ("Diapers used per day", 3)); s.gap(9)
s.section("Three things to try next month")
s.checks(["Compare the price per ounce (formula) and per diaper, not the price per box.", "Check the next diaper size before you stock up. Babies outgrow sizes 1 and 2 fast.", "Ask your pediatrician's office for formula samples and manufacturer coupons."], 9.2, 3)
s.end(1, NB); s.save(); preview(pdf, f"{I}/baby-monthly-budget-tracker.jpg")
