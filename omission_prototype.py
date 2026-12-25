"""
Does de-identification change what an omission detector finds?

A tiny prototype with INVENTED stories only (no real accounts).
Each story is a graph: people and institutions are nodes, and an arrow
means "this person told / called / referred / replied to that one".
The detector asks one question: is there a path from the Survivor to a Response?
If not, it flags a possible omission, for a human to review.
"""

import networkx as nx


def build_story(institution_replied):
    """Make one invented story as a directed graph."""
    G = nx.DiGraph()
    G.add_edge("Survivor", "Sara")          # the survivor tells a friend (Sara is invented)
    G.add_edge("Sara", "Hotline")           # the friend calls a support line
    G.add_edge("Hotline", "Institution")    # the support line refers the case
    if institution_replied:
        G.add_edge("Institution", "Response")   # the institution answers
    return G


def apply_policy(G, policy, entity):
    """Return a copy of the story after one de-identification policy."""
    H = G.copy()
    if policy == "remove":
        H.remove_node(entity)                                   # delete the entity
    elif policy == "mask":
        H = nx.relabel_nodes(H, {entity: "[PERSON]"})           # replace the name by a tag
    elif policy == "generalize":
        H = nx.relabel_nodes(H, {entity: "a friend"})           # replace by a general term
    return H                                                    # "original" changes nothing


def flags_omission(G):
    """The detector: True if there is no path from Survivor to Response."""
    if "Survivor" not in G or "Response" not in G:
        return True
    return not nx.has_path(G, "Survivor", "Response")


stories = [
    ("A: institution replied", True),
    ("B: institution never replied", False),
]
policies = ["original", "remove", "mask", "generalize"]

print(f"{'Story':32} {'Policy':11} {'Nodes':6} {'Flags omission':15} Verdict")
print("-" * 80)

for story_name, replied in stories:
    truly_missing = not replied                    # what is really true about the story
    for policy in policies:
        S = apply_policy(build_story(replied), policy, "Sara")
        flagged = flags_omission(S)
        if flagged and not truly_missing:
            verdict = "FALSE omission"
        elif not flagged and truly_missing:
            verdict = "MISSED omission"
        else:
            verdict = "correct"
        print(f"{story_name:32} {policy:11} {S.number_of_nodes():<6} {str(flagged):15} {verdict}")
