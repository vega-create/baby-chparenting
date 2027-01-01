#!/usr/bin/env python3
"""Newborn feeding and diaper log. Usage: python3 scripts/printables/make_forms.py"""
import os
from sheetkit import Sheet, preview
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
pdf = f"{R}/public/downloads/newborn-feeding-diaper-log.pdf"
s = Sheet(pdf, "Newborn Feeding and Diaper Log", "baby.chparenting.com", "#1d4ed8", "#eef4ff")
N = "Free printable. Not medical advice; your pediatrician's plan comes first."

s.head("Newborn Feeding and Diaper Log", "One page per 24 hours. Start a new page at midnight, or at the same hour every day.")
s.fields(("Baby's name", 5), ("Date", 2.4), ("Day of life (birth day = day 1)", 3.2)); s.gap(9)
s.table([("Feed\nstarted", 13), ("Breast\nL min", 10), ("Breast\nR min", 10), ("Bottle\namount", 12), ("Milk or\nformula", 13), ("Wet", 8), ("Dirty", 8), ("Stool\ncolor", 12), ("Notes: latch, spit-up, sleepy", 32)], 14, h=32.5, head_h=26)
s.section("Totals for the day")
s.fields(("Feeds", 1), ("Wet diapers", 1), ("Dirty diapers", 1), ("Bottle total", 1), ("Weight, if checked", 1.3), ("Temperature, if checked", 1.5), h=30); s.gap(9)
s.para("Feeds: most newborns eat 8 to 12 times in 24 hours (CDC, AAP). Diapers: compare today's totals with the day-by-day table on page 2.", 9, s.soft)
s.end(1, N)

s.head("First Two Weeks at a Glance", "Copy each day's totals here and take this page to the first checkups.")
mins = [("1", 1, 1), ("2", 2, 3), ("3", 5, 3), ("4", 6, 3), ("5", 6, 3), ("6", 6, 3), ("7", 6, 3)]
rows = [[d, "", "", "", f"{w}+", "", f"{p}+", "", ""] for d, w, p in mins] + [[str(d), "", "", "", "", "", "", "", ""] for d in range(8, 15)]
s.table([("Day", 7), ("Date", 13), ("Feeds", 9), ("Wet", 9), ("CDC\nminimum", 11), ("Dirty", 9), ("CDC\nminimum", 11), ("Stool color", 15), ("Weight", 16)], rows, h=17.6, head_h=25)
s.para("The CDC minimums are for breastfed babies in the first week. Stool normally goes from black or dark green to yellow during that week. Breastfed babies should be back to birth weight by day 10 to 14.", 8.8, s.soft)
s.gap(6)
s.note("Call the baby's health care provider right away if", "there are fewer than 6 wet diapers or fewer than 3 dirty diapers a day by day 5, your baby is still losing weight after day 5, the skin looks yellow, or you are worried for any reason. You do not need to finish the log first.")
s.section("Checkups")
s.table([("Date and time", 24), ("With", 24), ("Weight", 14), ("What they told us", 38)], 2, h=24)
s.section("Questions to ask")
for _ in range(3):
    s.c.setStrokeColor(s.line); s.y -= 20; s.c.line(s.M, s.y, s.W - s.M, s.y)
s.gap(10)
s.sources([("CDC, Newborn Breastfeeding Basics (diaper counts, weight, warning signs)", "https://www.cdc.gov/infant-toddler-nutrition/breastfeeding/newborn-basics.html"),
           ("CDC, How Much and How Often to Feed Infant Formula", "https://www.cdc.gov/infant-toddler-nutrition/formula-feeding/how-much-and-how-often.html"),
           ("AAP HealthyChildren.org, How to Tell if Baby Is Getting Enough Milk", "https://www.healthychildren.org/English/ages-stages/baby/breastfeeding/Pages/How-to-Tell-if-Baby-is-Getting-Enough-Milk.aspx")])
s.end(2, N); s.save()
preview(pdf, f"{R}/public/images/downloads/newborn-feeding-diaper-log.jpg")
