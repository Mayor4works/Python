# LOOPING THROUGH ENTIRE LIST

magicians = ["alice", "david", "carolina"]

for magician in magicians:
    print(f"{magician.title()}, that was a great trick!!")
    print(f"I cant wait to see your next trick, {magician.title()}.\n")
          

print("Thank you, everyone. That was a great magic show!")

print("\n")

# AVOIDING INDENTATION ERRORS
# NOTE : RESULTS IN INDENTATION ERROR
# magicians = ["alice", "david", "carolina"]
# for magician in magicians:
# print(magician)


# FORGETTING TO INDENT ADDITIONAL  LINES (LOGICAL ERROR)
magicians = ["alice", "david", "carolina"]

