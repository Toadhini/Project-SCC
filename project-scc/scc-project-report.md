# Project Report - Network Analysis SCCs

## Baseline

### Design Experience
I discuss

Knowing that I will need to keep track of visited nodes, I believe a set is the best option to use.
To keep track of the pre and post order numbers, I believe a list is the best option to use.
I believe that creating a counter is the best option to keep track of where we are in the pre and post counting.
Doing this recursively makes the most sense to me so creating a helper function to call upon its self in prepost seems like a good idea\
Going off the logic I know I have to add the first node A 

### Theoretical Analysis - Pre/Post Order Traversal

#### Time Complexity Analysis

**Assumptions:**
- V = number of vertices in the graph
- E = number of edges in the graph
- Graph is represented as an adjacency list (dictionary)

**Analysis:**

1. **Sorting operations:**
   - Sorting graph keys: O(V log V)
   - Sorting neighbors for each node: O(E log(max_degree))
   - In practice, for sparse graphs, this is dominated by O(V log V)

2. **DFS traversal:**
   - Each vertex is visited exactly once: O(V)
   - Each edge is examined exactly once: O(E)
   - All other operations (set operations, counter increments) are O(1)

3. **Total time complexity:**
   - Without sorting: O(V + E)
   - With sorting: O(V log V + E log(max_degree))
   - For dense graphs where E ≈ V², sorting neighbors dominates
   - For sparse graphs where E ≈ V, sorting keys dominates

**Final Time Complexity: O(V + E)** (assuming sorting is a lower-order term or considering only the DFS traversal itself)

**Note:** If we account for sorting, the complexity is O(V log V + E log(max_degree)), but the standard DFS time complexity is **O(V + E)**.

#### Space Complexity Analysis

**Assumptions:**
- V = number of vertices in the graph
- Graph can be disconnected (multiple components)

**Analysis:**

1. **Data structures:**
   - `visited` set: stores up to V nodes → O(V)
   - `trees` list: stores pre/post numbers for all V nodes → O(V)
   - `counter` list: O(1)

2. **Recursion call stack:**
   - In worst case (linear graph): depth is V → O(V)
   - In best case (star graph): depth is 2 → O(1)
   - Average case depends on graph structure

3. **Total space complexity:**
   - Data structures: O(V)
   - Recursion stack: O(V) worst case
   - Combined: O(V) + O(V) = O(V)

**Final Space Complexity: O(V)**

### Empirical Data

| Density Factor | Size  |    V    |    E    | Time (sec) |
| -------------- | ----- | ------- | ------- | ---------- |
| 0.25           | 10    | 10.0    | 12.8    | 0.0        |
| 0.25           | 50    | 50.0    | 61.6    | 0.0        |
| 0.25           | 100   | 100.0   | 123.5   | 0.0        |
| 0.25           | 500   | 500.0   | 616.1   | 0.0        |
| 0.25           | 1000  | 1000.0  | 1242.3  | 0.0        |
| 0.25           | 2000  | 2000.0  | 2496.5  | 0.001      |
| 0.25           | 4000  | 4000.0  | 4982.6  | 0.002      |
| 0.25           | 8000  | 8000.0  | 9967.0  | 0.004      |
| 0.5            | 10    | 10.0    | 17.7    | 0.0        |
| 0.5            | 50    | 50.0    | 85.2    | 0.0        |
| 0.5            | 100   | 100.0   | 173.1   | 0.0        |
| 0.5            | 500   | 500.0   | 872.2   | 0.0        |
| 0.5            | 1000  | 1000.0  | 1770.4  | 0.001      |
| 0.5            | 2000  | 2000.0  | 3551.4  | 0.001      |
| 0.5            | 4000  | 4000.0  | 7147.2  | 0.002      |
| 0.5            | 8000  | 8000.0  | 14361.9 | 0.004      |
| 1              | 10    | 10.0    | 24.5    | 0.0        |
| 1              | 50    | 50.0    | 134.1   | 0.0        |
| 1              | 100   | 100.0   | 272.5   | 0.0        |
| 1              | 500   | 500.0   | 1429.5  | 0.0        |
| 1              | 1000  | 1000.0  | 2921.5  | 0.001      |
| 1              | 2000  | 2000.0  | 5928.1  | 0.001      |
| 1              | 4000  | 4000.0  | 12010.6 | 0.002      |
| 1              | 8000  | 8000.0  | 24327.1 | 0.004      |
| 2              | 10    | 10.0    | 36.1    | 0.0        |
| 2              | 50    | 50.0    | 239.4   | 0.0        |
| 2              | 100   | 100.0   | 499.2   | 0.0        |
| 2              | 500   | 500.0   | 2710.2  | 0.0        |
| 2              | 1000  | 1000.0  | 5589.5  | 0.001      |
| 2              | 2000  | 2000.0  | 11450.9 | 0.002      |
| 2              | 4000  | 4000.0  | 23462.8 | 0.003      |
| 2              | 8000  | 8000.0  | 47740.4 | 0.007      |
| 3              | 10    | 10.0    | 46.0    | 0.0        |
| 3              | 50    | 50.0    | 356.9   | 0.0        |
| 3              | 100   | 100.0   | 766.3   | 0.0        |
| 3              | 500   | 500.0   | 4321.3  | 0.0        |
| 3              | 1000  | 1000.0  | 8788.2  | 0.001      |
| 3              | 2000  | 2000.0  | 17810.6 | 0.002      |
| 3              | 4000  | 4000.0  | 36212.5 | 0.004      |
| 3              | 8000  | 8000.0  | 73442.4 | 0.008      |


### Comparison of Theoretical and Empirical Results

- Theoretical order of growth: *copy from section above* 
- Measured constant of proportionality for theoretical order: 

![img](img.png)
![SCC graph 1.png](../../Desktop/SCC%20graph%201.png)
- Empirical order of growth (if different from theoretical): 

![img](img.png)


*Fill me in*

## Core

### Design Experience

*Fill me in*

### Theoretical Analysis - SCC

#### Time 

*Fill me in*

#### Space

*Fill me in*

### Empirical Data


| density factor | size  | V | E | runtime |
|----------------|-------|---|---|---------|
| 0.25           | 10    |   |   |         |
| 0.25           | 50    |   |   |         |
| 0.25           | 100   |   |   |         |
| 0.25           | 500   |   |   |         |
| 0.25           | 2000  |   |   |         |
| 0.25           | 4000  |   |   |         |
| 0.25           | 80000 |   |   |         |
| 0.5            | 10    |   |   |         |
| 0.5            | 50    |   |   |         |
| 0.5            | 100   |   |   |         |
| 0.5            | 500   |   |   |         |
| 0.5            | 2000  |   |   |         |
| 0.5            | 4000  |   |   |         |
| 0.5            | 8000  |   |   |         |
| 1              | 10    |   |   |         |
| 1              | 50    |   |   |         |
| 1              | 100   |   |   |         |
| 1              | 500   |   |   |         |
| 1              | 2000  |   |   |         |
| 1              | 4000  |   |   |         |
| 1              | 8000  |   |   |         |
| 2              | 10    |   |   |         |
| 2              | 50    |   |   |         |
| 2              | 100   |   |   |         |
| 2              | 500   |   |   |         |
| 2              | 2000  |   |   |         |
| 2              | 4000  |   |   |         |
| 2              | 8000  |   |   |         |
| 3              | 10    |   |   |         |
| 3              | 50    |   |   |         |
| 3              | 100   |   |   |         |
| 3              | 500   |   |   |         |
| 3              | 2000  |   |   |         |
| 3              | 4000  |   |   |         |
| 3              | 8000  |   |   |         |



### Comparison of Theoretical and Empirical Results

- Theoretical order of growth: *copy from section above* 
- Measured constant of proportionality for theoretical order: 
- Empirical order of growth (if different from theoretical): 
- Measured constant of proportionality for empirical order: 

![img](img.png)

*Fill me in*

## Stretch 1

### Design Experience

*Fill me in*

### Articulation Points Discussion 

*Fill me in*

## Stretch 2

### Design Experience

*Fill me in*

### Dataset Description

*Fill me in*

### Findings Discussion

*Fill me in*

## Project Review

*Fill me in*
