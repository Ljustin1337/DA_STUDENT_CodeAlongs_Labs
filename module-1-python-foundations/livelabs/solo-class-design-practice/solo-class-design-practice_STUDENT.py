#!/usr/bin/env python3
"""Lab: Solo Class Design Rep
GitBook Quest 1.8: Meet the Objects

HOW TO RUN
    Open a terminal in this file's folder and run:
        python3 solo-class-design-practice_STUDENT.py
    Or make it executable once:
        chmod +x solo-class-design-practice_STUDENT.py
    and from then on run it directly:
        ./solo-class-design-practice_STUDENT.py
    The first line, #!/usr/bin/env python3 (the "shebang"), is what
    makes ./ work. python3 <file> ignores it as a comment.

ANSWER EVERYTHING IN THIS FILE
    - Code goes under each step's banner.
    - Written answers go in # comments under each "# Your answer:"
      line.
    - Run the file after every change. It runs top to bottom, so a
      later step can use anything an earlier step made.

HINTS live in the worksheet (LiveLabOverview&Steps.md), collapsed
under each step. Open one only when you are stuck.

SUBMIT
    Commit this file (you may rename it solo-class-design-practice.py) to your own data
    challenge repo, inside your Module 1 folder. Paste its direct GitHub URL
    into the LMS.
"""

# ===== Step 1: Read the Stakeholder Need =====
# A new stakeholder need. Not the board-game or office-supply domain from
# lecture, and not one of the project's own 4 scenarios.

# Your answer:
# The stakeholder needs us to indentify what tools are and how many of each tool is avaliable. 
# Also, which tool is in need of a safety check prior to lending out to the community. 
#

# ===== Step 2: Decide Your Attributes, Each With a Reason From the Scenario =====

# Your answer:

# Tool - class 
# current_borrower: Tracks the name of the person who currently has the tool checked out so we know who to contact to get it back.
# tool_type: Categorizes the tool (e.g., gardening, power tool, hand tool) to help users search the inventory.
# in_storage: A True/False flag that keeps track of whether the tool is on hand and available to be lent out.
# needs_fixing: A True/False flag to identify if a returned tool is broken and needs to be sent out for repair.
# name: Identifying the tool name 

# ===== Step 3: Write __init__ and a Method, From Scratch =====
# There is no single correct design here. Your class name, your attribute
# names and your method can all differ from everyone else's and still be
# right. The test is whether each one traces back to the stakeholder
# paragraph.

# TODO: Write __init__ and a Method, From Scratch


class Tool:
    def __init__(self, name, tool_type):
        self.name = name
        self.tool_type = tool_type
        self.current_borrower = None
        self.in_storage = True 
        self.needs_fixing = False

    def out_time(self, lent_to):
        self.current_borrower = lent_to
        self.in_storage = False


        
    


        
# ===== Step 4: Instantiate 2+ Objects, Confirm Independent Storage =====
# The same proof Day 13's lecture asked for, now on a class you designed
# yourself. Predict what each print() will show before you run it.

# TODO: Instantiate 2+ Objects, Confirm Independent Storage

# ===== Step 5: Justify Your Design Choice in 2-3 Sentences =====

# Your answer:
#
#

# ----- Share Out -----
# Last 15 minutes, back together as a class. Bring:
#
# Come ready to show your class and defend it. Specifically:
# - The attribute list you chose, and for each one, the phrase in the
#   coordinator's request it came from. If you can't point at a phrase for
#   an attribute, say so - that's a real finding, not a failure.
# - One attribute you considered and rejected, and why. - Your method: what
#   question does it answer, and why would the coordinator reach for it
#   first?
# - Anything you got stuck on. Designing from a paragraph with nobody to
#   check against is genuinely hard, and naming where it was hard is worth
#   more to the room than a tidy answer.
#
# Expect to be asked "why that attribute and not another?" - there is no
# single right list here, so the reasoning IS the answer.
#
# Be ready to answer "why did you do it that way?"

# Your notes for the share out:
#
#
