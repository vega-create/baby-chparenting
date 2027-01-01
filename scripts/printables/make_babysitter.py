#!/usr/bin/env python3
"""Babysitter information sheet. Usage: python3 scripts/printables/make_babysitter.py"""
import os
from sheetkit import Sheet, preview
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
pdf = f"{R}/public/downloads/babysitter-information-sheet.pdf"
s = Sheet(pdf, "Babysitter Information Sheet", "baby.chparenting.com", "#1d4ed8", "#eef4ff")
N = "Free printable. Not medical advice; follow your pediatrician's instructions."

s.head("Babysitter Information Sheet", "Page 1 stays the same for months. Fill it in once and keep it on the fridge.")
s.note("Life-threatening emergency: 911          Poison Help: 1-800-222-1222 (24 hours, US)", "Call 911 first, then call us. Read out the address below. For a fire, take the children outside first and call from there.")
s.fields(("Our address", 8), ("Nearest cross street", 4))
s.fields(("Parent 1: name", 4), ("Cell", 3), ("Parent 2: name", 4), ("Cell", 3))
s.fields(("If you can't reach us: name and relationship", 6), ("Phone", 3), ("How far away", 3))
s.fields(("Neighbor who can come over", 6), ("Phone", 3), ("House no.", 3))
s.fields(("Pediatrician", 5), ("Phone", 3), ("Nearest emergency room", 5))
s.fields(("Insurance company", 5), ("Member number", 4), ("Policyholder", 4)); s.gap(9)
s.section("The children")
s.table([("Name", 20), ("Date of birth", 13), ("Weight (and date)", 19), ("Allergies (write NONE if none)", 25), ("Health conditions", 23)], 3, h=32)
s.section("If there's an allergic reaction or a known condition flares up")
s.fields(("What it looks like", 5), ("What to do, and where the medicine is", 7), h=42); s.gap(9)
s.section("Where things are")
s.fields(("First aid kit", 1), ("Flashlight", 1), ("Fire extinguisher", 1), ("Spare key", 1))
s.fields(("Two ways out of the house", 1), ("Where to meet outside", 1), ("Rooms that are off limits", 1)); s.gap(9)
s.section("House rules")
s.fields(("Visitors", 1), ("Phone, photos and posting", 1), ("Screens for the children", 1))
s.fields(("Pets", 1), ("Food the sitter can have", 1), ("Wi-Fi", 1))
s.end(1, N)

s.head("Today's Plan", "Print a new page 2 each time, because babies change their minds about naps.")
s.fields(("Date", 2), ("We're at (place, address, phone)", 7), ("Back by", 2)); s.gap(9)
s.section("Feeding")
s.table([("Time", 12), ("What and how much", 38), ("Where it is, how to warm it", 32), ("Last one was at", 18)], 4, h=23)
s.fields(("Foods not allowed", 6), ("How our baby shows hunger and fullness", 6)); s.gap(9)
s.section("Sleep")
s.fields(("Nap or bedtime", 3), ("What we do before sleep", 6), ("If baby wakes up", 5), h=34); s.gap(9)
s.section("Medicine (only what is written here)")
s.table([("Child", 16), ("Medicine", 26), ("Exact dose", 16), ("Time", 12), ("Last given", 14), ("Parent's initials", 16)], 2, h=22)
s.section("Crying: what usually works")
s.fields(("1", 1), ("2", 1), ("3", 1)); s.gap(9)
s.note("If nothing works, it's OK to stop trying for a few minutes", "Put the baby on their back in the empty crib, close the door and breathe. Check again in a few minutes. Call us, at any hour and for any reason. Never shake a baby.")
s.section("Four rules we don't bend")
s.checks(["Sleep: on the back, in the crib, with nothing else in it. If the baby falls asleep in a swing, car seat or on you, move them to the crib",
          "Bath: skip it unless we've asked for one. If you do give a bath, stay within arm's reach the whole time",
          "Never leave the children alone in the house or the car, even for a minute, and never open the door to strangers",
          "Milk left in the bottle goes out: formula within 1 hour of starting the feed, breast milk within 2 hours after the baby is finished. Never warm a bottle in the microwave"], gap=5)
s.end(2, N)

s.head("Sitter's Notes and Walk-Through", "The sitter fills in the top. The bottom is for the two of you, before the first time you leave.")
s.fields(("Date", 2), ("Sitter's name", 4), ("Arrived", 2), ("Left", 2)); s.gap(9)
s.section("What happened while you were out")
s.table([("Time", 11), ("Fed: what, how much", 27), ("Diaper: wet / dirty", 19), ("Slept: from, to", 19), ("Notes", 24)], 9, h=23)
s.fields(("Medicine given: what, how much, what time", 6), ("Bumps, falls, rashes, fever: what time, what you did", 7), h=38)
s.fields(("Calls or visitors", 6), ("A good moment from today", 7)); s.gap(9)
s.note("Call us right away for", "Any fall or hit to the head; a temperature of 100.4\u00b0F or higher in a baby under 3 months (the pediatrician needs to know at once); a refused feed; a rash or swelling; crying you can't calm; or anything that worries you. If a child isn't breathing, can't be woken or is having a seizure, call 911 first.")
s.section("Before the first time: walk through together (allow an hour)")
s.checks(["Checked references, and asked about CPR and first aid training", "Sitter met the children and did one diaper, one feed and one nap routine with us there", "Walked both ways out, and tried the door locks and the gates", "Found the first aid kit, flashlight and medicines; medicines are locked away again",
          "Saved our numbers, the neighbor and Poison Help in the sitter's phone", "Talked about pay, driving and what time we'll be back", "Any gun in the home is unloaded and locked, with ammunition locked separately"], gap=4)
s.gap(4)
s.sources([("AAP HealthyChildren.org, Babysitting Reminders", "https://www.healthychildren.org/English/safety-prevention/at-home/Pages/babysitting-reminders.aspx"),
           ("AAP HealthyChildren.org, Safe Sleep", "https://www.healthychildren.org/English/ages-stages/baby/sleep/Pages/Preventing-SIDS.aspx"),
           ("AAP HealthyChildren.org, Fever: When to Call the Pediatrician", "https://www.healthychildren.org/English/health-issues/conditions/fever/Pages/When-to-Call-the-Pediatrician.aspx"),
           ("CDC, Breast Milk Storage and Infant Formula Preparation", "https://www.cdc.gov/breastfeeding/breast-milk-preparation-and-storage/handling-breastmilk.html")])
s.end(3, N); s.save()
preview(pdf, f"{R}/public/images/downloads/babysitter-information-sheet.jpg")
