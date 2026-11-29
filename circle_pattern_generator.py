
# Original code was from a discrete structures final project
# with dev TahirPeeleDEV on Github, code from this project
# was slightly altered to fit into this new project, 
# original file can be found in his Github under 
# Developing-a-Computer-Algorithm-for-Complex-Crochet-Patterns

# Author: Wallie Moid
# Purpose: Program will generate crochet circle patterns for users using user inputs

import math

def start(): #website will use flask but i'll keep this here cuz why not
    stitches = int(input("Enter # of base stitches you would like for round #1 (must be 3+): "))
    if stitches <= 2:
        print("Thats not possible try again")
        start()
    else:
        rounds = int(input("How many rounds would you like?: "))
        if rounds < 1:
            print ("Thats not possible try again")
            start()
        else:
            plate_charger(stitches,rounds)

def plate_charger(stitches,rounds):
    """
    in crochet the formula would be (# of single crochet + # of increases * 2(every increase is 2)) + stitches
    the explicit formula would be m*stitches
    the implicit formula would be previous value + stitches
    this creates a sequence of the total stitches you should get for each round
    to code this we can make a simple loop that adds the number of stitches to itself for every iteration of the loop
    """

    # input validation!
    if stitches <= 2:
        raise ValueError("Starting stitches must be 3 or more.")

    if rounds < 1:
        raise ValueError("Rounds must be at least 1.")

    single_crochet = 1 #will increase after the first 2 rounds
    total_stitches = 0 #always starts at 0
    stitchSequence = [] #array for the final sequence

    # stores individual round instructions for the website!
    pattern = []

    for x in range (1,rounds+1):
        if x == 1:
            total_stitches += stitches

            # stores the og print message instead of only printing it
            instructions = f"({stitches} single crochet) * 1"
            print(f"Round {x}: ({stitches} single crochet) "f"* 1 ({total_stitches})")

        elif x == 2:
            total_stitches += stitches

            # store the original print message
            instructions = f"(1 increase) * {stitches}"
            print(f"Round {x}: (1 increase) "f"* {stitches} ({total_stitches})")

        else:
            total_stitches += stitches

            # store the original print message
            instructions = f"({single_crochet} sc, 1 inc) * {stitches}"
            print(f"Round {x}: ({single_crochet} sc, 1 inc) * {stitches} ({total_stitches})")

            single_crochet += 1

        stitchSequence.append(total_stitches)

        # Save each round's info for Flask to return to JS
        pattern.append({
            "round": x,
            "instructions": instructions,
            "total_stitches": total_stitches
        })

    #print("The sequence of total stitches afer every round is: ", stitchSequence)

    #returns the generated results
    return {
        "pattern": pattern,
        "stitch_sequence": stitchSequence
    }


if __name__ == "__main__":
    start()
