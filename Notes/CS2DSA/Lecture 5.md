
# Graphs
## Undirected Graphs
![[Pasted image 20251027212000.png]]
- Graphs are ubiquitous in CS
	- A graph G is a network of **nodes** or **verticies** V joined by **edges** E
	- Edges can be traversed in both directions
	- A **path** is a sequence of nodes joined by edges
	- nodes joined by edges are next to each other
## Graph Variations
- In a directed graph edges can only be traversed in one direction
- ![[Pasted image 20251027212053.png]]
	- A simple graph forbids self loops and parallel edges.
## Graph Applications

| Application      | node                 | edge           |
| ---------------- | -------------------- | -------------- |
| road map         | town                 | road           |
| website          | page                 | link           |
| circuit          | electronic component | wire           |
| comptuer network | server               | ethernet cable |
| software         | method               | call           |
| social network   | person               | friendships    |
| data structure   | object               | pointer        |

## Adjacent Matrix Representation
- An Adjacent matrix uses a 2D array to store edges
	- A[i]  [j] = 1 Where there is an edge from node *i* to node *j*
	- Good for dense graphs

## Adjacent List Representation
- An adjacent list uses an array of linked lists to store edges
	- A[i] is a list of vertices adjacent to node *i*

## Node labels & Edge Labels
- Use labels for nodes and edges often


## Sub string matching
### Finite state Automata
- In cs we use Automaton to refer to a machine that has less computational power than a computer
	- A FSA is a machine that recognises words
	- If you give it an input, it either accepts it or rejects it
	- The set of words a FSA accepts is called its **language**
	- The class of languages accepted by FSA is called regular languages
	- We can use FSA to recognise patterns(**substrings** or **regular expressions**) in strings

### What is a Finite State Automaton?
- The program for an FSA is usually represented as a directed graph.
- Nodes in the graph are states.
- There is one initial state marked by an incoming arrow
- Some states are accepting or final.
![[Pasted image 20251027214535.png]]


### Notation for FSA
![[Pasted image 20251027215406.png]]

### Nondeterministic Finite State Automata
- An FSA is a **nondeterministic** if there is sometimes more than one choice
-
### Epsilon Transitions
-  For convience, we use a sepcial label ![[Pasted image 20251027224411.png]]
	- indicate a transition that can be taken without consuming an input character

### Implementing nondeterministic FSA
- Use Backtracking
- Evaluate all options in parallel
- Convert NFA to DFA


## Regular Expressions
- 