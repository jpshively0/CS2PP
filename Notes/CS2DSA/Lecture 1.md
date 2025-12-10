# Algorithms

- Definition
    
    - A well defined sequence of steps to solve a problem.
- Properties
    
    - Finiteness
        - Guaranteed to terminate
    - Definiteness
        - Unambiguously described steps
    - Input
        - zero or more
    - Output
        - One or more
    - Effectiveness
        - Steps simple enough for a computer or human clerk to follow
    - Also can add: Correctness
        - Guaranteed to give right answer
    
    # Data Structures
    
- All algorithms operate on data.
    
    - Algorithms + Data Structures = Programs
- How the data is stored affects the efficency of different operations
    
    - Efficenecy means speed (time) or memory usage (space)

# Lists

- Want to store a _**list**_ of values
    
    - Most obv answer: Arrays
    - Second most: Linked lists
- Linked Lists
    
    - A linked list is a fundamental data structure. It allows efficient insertion and deletion operations compared to arrays.
- Hash tables
    
    - common data structure that allows for fast searching.
- Quick sort
    
    - Common algorithm for fast sorting of an array.

# Maps

- A map stores a key and associates them with values
    
    ![Screenshot from 2025-09-29 20-53-31.png](attachment:da406a77-0b7e-4296-a2a5-44b1ce7fb4b4:Screenshot_from_2025-09-29_20-53-31.png)
    

# Lists as Maps

- A **Map** needs to support the following operations
    
    - Insert(k,v) - add the **mapping** k→v to the map
    - get(k) - get the value v associated with k
    - remove(k) - remove the key k and its associated v
    
    # Hash Tables
    
    - Hash tables use arrays to give a map with fast operations.
        - Write a function hash(), such that hash(k) is a small integer called a hash code
        - make