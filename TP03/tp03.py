# Binome : Chaghoub Amina et Guerniche Nour El Houda

from Bio import Phylo
import matplotlib.pyplot as plt
import sys

tree = Phylo.read("tree.nwk", "newick")

Phylo.draw_ascii(tree)

organisms = [leaf.name for leaf in tree.get_terminals()]
print("Organisms:", organisms)

print("Number of organisms:", tree.count_terminals())

print("Number of internal nodes:", len(tree.get_nonterminals()))

print("Number of branches:", len(list(tree.find_clades())) - 1)

distance = tree.distance("Human", "Chimpanzee")
print("Evolutionary distance:", distance)

ancestor = tree.common_ancestor("Human", "Chimpanzee")
print("Common ancestor:", ancestor)
print("Branch length:", ancestor.branch_length)

ancestor.color = "red"
ancestor.clades[0].color = "black"
ancestor.clades[1].color = "black"

plt.figure(figsize=(10, 7))

Phylo.draw(tree, axes=plt.gca(), branch_labels=lambda c: c.branch_length, do_show=False)

plt.savefig("phylogenetic_tree.png", dpi=200)

if "--save-only" not in sys.argv: plt.show()