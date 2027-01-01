#!/usr/bin/env python3
"""Baby-proofing checklist. Usage: python3 scripts/printables/make_babyproofing.py"""
import os
from sheetkit import Sheet, preview
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
pdf = f"{R}/public/downloads/baby-proofing-checklist.pdf"
s = Sheet(pdf, "Baby-Proofing Checklist by Room", "baby.chparenting.com", "#1d4ed8", "#eef4ff")
N = "Free printable. No device replaces an adult watching."

s.head("Baby-Proofing Checklist by Room", "Get down on the floor and look at each room from your baby's height. List what to buy on page 3.")
s.section("Do these first, before your baby crawls")
s.checks(["Dressers, bookcases and TVs are anchored to the wall; the stove has an anti-tip bracket", "Medicines, cleaners and laundry packets are locked up, out of sight and reach",
          "Anything with a button or coin battery has a screwed-shut cover, or is out of reach", "Smoke alarms work on every level, in each bedroom and outside sleeping areas", "A carbon monoxide alarm works outside the bedrooms",
          "Everyone who watches the baby knows the bath rule: stay within arm's reach, every second"], gap=7)
s.gap(5); s.section("Living room")
s.checks(["Window coverings are cordless, or cords are shortened and anchored out of reach", "Outlets have covers a child can't pull off and that are too big to choke on", "Sharp table and hearth edges are padded, and the pads are stuck on firmly",
          "Fireplace, heater and radiator are screened off", "Coins, beads, magnets, small toy parts and plastic bags are off the floor", "Remotes and toys are not on top of furniture a child could climb", "Houseplants are checked with Poison Help, or moved out of reach"], gap=7)
s.gap(5); s.section("Kitchen")
s.checks(["Low cabinets and drawers with cleaners, knives, matches or lighters have locks", "Coffee pot and toaster cords don't hang over the edge", "Trash can has a child-resistant lid or is behind a locked door", "High chair straps work and are used every time"], gap=7)
s.gap(5); s.section("Bathroom")
s.checks(["Water heater is set to 120\u00b0F or lower", "Tub has a non-slip surface", "Toilet has a lock, or the bathroom door stays closed with a knob cover", "Medicines, mouthwash and cosmetics are locked up, and so is the purse that carries them", "Bath seat or ring: used only with an adult right there, because it is not a safety device"], gap=7)
s.end(1, N)

s.head("Checklist by Room, continued", "Do stairs and windows before your baby starts to pull up.")
s.section("Nursery and bedrooms")
s.checks(["Crib meets current safety standards, with no missing, loose or broken parts", "Mattress is firm and flat with only a fitted sheet: no pillows, blankets, bumpers or soft toys", "Crib is away from window blinds and curtain cords", "Dresser and changing table are anchored to the wall", "Nightstand has no pills, coins, lip balm or small jewelry on it"])
s.gap(6); s.section("Stairs, doors and windows")
s.checks(["Gate at the top of the stairs is screwed into the wall", "Gate at the bottom of the stairs", "No accordion gate or old V-shaped gate that could trap a head, neck or arm; no pet gates", "Upstairs windows have guards or open 4 inches or less (a screen won't stop a fall)", "One window per room can still be opened by an adult to get out in a fire", "Chairs, sofas and low tables are away from windows", "Doors to the garage, basement and laundry have a lock or knob cover"])
s.gap(6); s.section("Laundry, garage and yard")
s.checks(["Detergent packets are in a sealed container, locked away", "Antifreeze, fuel, pesticides and paint are locked up in their original packaging", "Buckets and wading pools are emptied right after use", "Pool or spa has a fence on all four sides with a self-closing, self-latching gate"])
s.gap(6); s.section("Visitors and other homes")
s.checks(["Guests' bags and coats go in a closed room or on a high shelf", "Unfinished drinks are emptied right away; nicotine, vape liquid and edibles are locked up", "Grandparents and sitters have a copy of this list", "Any gun is stored unloaded in a locked case, with ammunition locked separately"])
s.gap(6); s.section("In our home, also")
for _ in range(5): s.checks(["_" * 84], gap=12)
s.end(2, N)

s.head("Emergency Numbers and Fix List", "Put this page on the fridge. Babies change fast, so walk through the rooms again on the dates below.")
s.note("Life-threatening emergency: 911", "Call 911 if a child is unconscious, not breathing or having a seizure.")
s.note("Poison Help: 1-800-222-1222 (24 hours, US)", "Call if a child may have swallowed or touched something harmful. Don't make the child vomit.")
s.note("Swallowed a button or coin battery: 1-800-498-8666 (24 hours, US)", "Call the National Battery Ingestion Hotline and go to the emergency room. Don't wait for symptoms: a battery stuck in the throat can cause severe damage in 2 hours.")
s.fields(("Pediatrician", 4), ("Phone", 3), ("Nearest emergency room", 4)); s.fields(("Our address, for the sitter to read out", 7), ("Neighbor who can help: name, phone", 4)); s.gap(9)
s.section("To buy or fix")
s.table([("Room", 18), ("What", 46), ("Who", 14), ("By", 11), ("Done", 11)], 8, h=23)
s.section("Walk through again")
s.table([("When", 46), ("Date", 18), ("New things we found", 36)], [["Before crawling", "", ""], ["When your baby pulls up to stand", "", ""], ["When your baby walks", "", ""], ["When your child climbs or opens doors", "", ""]], h=23)
s.sources([("CPSC, Childproofing Your Home", "https://www.cpsc.gov/safety-education/safety-guides/kids-and-babies/Childproofing-Your-Home"),
           ("CPSC, Baby Safety Checklist", "https://www.cpsc.gov/s3fs-public/206%20Baby%20Safety%20Checklist_web_enNEW.pdf"),
           ("AAP HealthyChildren.org, Home Safety: Tips for Families With Young Children", "https://www.healthychildren.org/English/safety-prevention/at-home/Pages/home-safety-heres-how.aspx"),
           ("National Capital Poison Center, button batteries", "https://www.poison.org/battery")])
s.end(3, N); s.save()
preview(pdf, f"{R}/public/images/downloads/baby-proofing-checklist.jpg")
