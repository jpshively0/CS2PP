# RECAP

## Divide and Conquer

- **Divide** the problem of sorting one big array into smaller sub-problems that we can then **conquer**
    - Do this **recursively** until we get a ting base case problem that we can solve immediately
        - Then **combine** results

# Minimum/Maximum

- Obvious Logarithm of comparing each element to previously found smallest or reversed for max
- To find **both** use divide and conquer to find both.
    - Check if array is 1/2 elements
        - Split array left and right and find min max of those two subs
            - Combine min + max of subs
                - Check if x < y

## Analysis ~ How many comparisons?

- A **recurrence relation T(**n)
    - Function that calculates the “cost” of the an algorithm on input size n

# Comparing Algorithms

- For input size n, we want to be able to predict
    - How much **time (**in seconds) the algorithm takes
    - How much **space**(in bytes) the algorithm takes

# Computational Model

- Cannot easily estimate how long a program takes in seconds from source code
    - So apprx
        - All basic operations (arithmetic, primivitve variable assigments, array lookup)
            - take constant time: O(1)
        - A loop with _n_ iterations takes _n_ times the length of the loop body
        - Function calls take as long as the function body
        - Recursive functions → solve a **recursive equations**

# Big-O - Common Complexities

![image.png](attachment:ae78cfd5-ca32-4c99-b9fd-2c6ae9cf7c96:image.png)

# Mergesort

## Top-down

- split array into equal halves
    - recursively sort left, right
    - Combine: merge left,right maintaining sortedness
    - total time O(log _n_)

## vs. quicksort

- in practice quicksort is usually preferred
    
    - No random numbers needed to guarantee good performance
    - mergesort may perform better on **linked lists**
    - Mergesort is **stable**
    
    # Convex Hull
    
    - The smallest convex set that encloses all points of 2D space of points.
        
        # RECAP

## Divide and Conquer

- **Divide** the problem of sorting one big array into smaller sub-problems that we can then **conquer**
    - Do this **recursively** until we get a ting base case problem that we can solve immediately
        - Then **combine** results

# Minimum/Maximum

- Obvious Logarithm of comparing each element to previously found smallest or reversed for max
- To find **both** use divide and conquer to find both.
    - Check if array is 1/2 elements
        - Split array left and right and find min max of those two subs
            - Combine min + max of subs
                - Check if x < y

## Analysis ~ How many comparisons?

- A **recurrence relation T(**n)
    - Function that calculates the “cost” of the an algorithm on input size n

# Comparing Algorithms

- For input size n, we want to be able to predict
    - How much **time (**in seconds) the algorithm takes
    - How much **space**(in bytes) the algorithm takes

# Computational Model

- Cannot easily estimate how long a program takes in seconds from source code
    - So apprx
        - All basic operations (arithmetic, primivitve variable assigments, array lookup)
            - take constant time: O(1)
        - A loop with *n* iterations takes *n* times the length of the loop body
        - Function calls take as long as the function body
        - Recursive functions → solve a **recursive equations**

# Big-O - Common Complexities

![image.png](attachment:ae78cfd5-ca32-4c99-b9fd-2c6ae9cf7c96:image.png)

# Mergesort

## Top-down

- split array into equal halves
    - recursively sort left, right
    - Combine: merge left,right maintaining sortedness
    - total time O(log *n*)

## vs. quicksort

- in practice quicksort is usually preferred
    - No random numbers needed to guarantee good performance
    - mergesort may perform better on **linked lists**
    - Mergesort is **stable**
    
    # Convex Hull
    
    - The smallest convex set that encloses all points of 2D space of points.
        
