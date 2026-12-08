# APEX F1 — 15 Car Field Setup

## Purpose
This file defines the **15-car race field** for the APEX F1 commercial.
Use this as the fixed field setup for the full race generation.

The important rule is:
- the **first 5 cars** are the main cars
- the **remaining 10 cars** are support/background color cars
- all 15 cars must stay visually consistent throughout the whole video
- do **not** randomly replace cars shot to shot
- do **not** duplicate one car as multiple cars
- every car is **one fixed car identity**

---

## Locked field structure

### Main 5 cars
These 5 cars are the most important cars in the story.
They should be treated as hero/opponent cars and appear clearly.

1. **APEX AX-26**
   - fictional team hero car
   - primary car of the commercial
   - matte black / dark body
   - strong orange accents matching the shoe
   - clear APEX identity

2. **Audi R26**
   - silver / black
   - premium clean look
   - real-car-inspired opponent

3. **Ferrari SF-26**
   - red
   - instantly readable race opponent

4. **Mercedes-AMG W17**
   - silver / black / subtle teal
   - high-performance look

5. **Red Bull RB22**
   - dark blue with red / yellow energy accents
   - final major rival car

---

## Remaining 10 background color cars
These are not story-lead cars.
They are used to build the full racing field behind and around the main five.
They should look like proper F1-style race cars, but simpler.
They must each have **one unique fixed color identity**.

6. **Color Car 01** — yellow
7. **Color Car 02** — green
8. **Color Car 03** — white
9. **Color Car 04** — orange
10. **Color Car 05** — purple
11. **Color Car 06** — cyan / light blue
12. **Color Car 07** — dark grey
13. **Color Car 08** — pink
14. **Color Car 09** — gold
15. **Color Car 10** — navy blue

---

## Important generation rule
The race field should be built like this:

- **front/main recognizable story field:** APEX, Audi, Ferrari, Mercedes, Red Bull
- **rest of field:** the 10 color cars

This means the generator should understand:
- the 5 important cars are the story cars
- the other 10 cars fill the field naturally
- the color cars should not overpower the main 5
- the color cars should help the race feel full and believable

---

## Best use in the video

### Opening field shot
In the large field shot, all **15 cars** should appear at least once.
The 5 main cars should be identifiable.
The 10 color cars should fill the rest of the racing pack.

### Mid-race
The 5 main cars should appear more often in battles and overtakes.
The color cars can appear in the pack and traffic moments.

### Final battle
The most important final fight should focus on the main 5 cars, especially:
- APEX
- Ferrari
- Mercedes
- Red Bull

Audi can appear as one of the early important opponents.
The color cars stay mostly as field support in later sections.

---

## Continuity rules
Do not change these things during generation:

- APEX must stay the same car every time
- Audi must stay the same car every time
- Ferrari must stay the same car every time
- Mercedes must stay the same car every time
- Red Bull must stay the same car every time
- each of the 10 color cars must keep its own fixed color identity
- do not merge two cars into one identity
- do not create duplicate copies of the same livery as different cars
- do not swap the story cars with random new cars later

---

## Recommended instruction to the generator
Use the same 15 locked cars across the entire video.
The first 5 cars are the main story cars.
The remaining 10 cars are simpler color-coded field cars.
The field must stay consistent from beginning to end.
All 15 cars should appear in the opening field moment.
The main 5 cars should be the clearest and most repeated cars.
The 10 color cars should remain visible as support cars in the background and traffic shots.

---

## Short instruction version

Use a fixed **15-car field**.

### Main 5 cars:
- APEX AX-26
- Audi R26
- Ferrari SF-26
- Mercedes-AMG W17
- Red Bull RB22

### Remaining 10 support cars:
- yellow
- green
- white
- orange
- purple
- cyan
- dark grey
- pink
- gold
- navy blue

The first 5 cars are the key story cars.
The remaining 10 are background field color cars.
All 15 must remain consistent throughout the full race generation.
