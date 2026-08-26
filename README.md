
# Foundations of Artificial Intelligence 

This repository contains practical implementations and experiments developed for the Foundations of AI  
The projects demonstrate core AI concepts including:

- Search Algorithms
- Constraint Satisfaction Problems (CSP)
- Logic Programming
- Machine Learning
- Local Search Optimization

---

# Technologies Used

- Python 3.12
- Pygame
- NumPy
- PyTorch
- TorchVision
- Matplotlib
- Prolog

---

# Environment Setup

## 1. Clone the Repository

```bash
git clone  (https://github.com/surturn/aiStudies)
cd aiStudies
````

---

## 2. Create a Virtual Environment

### Windows


python -m venv .venv
.venv\Scripts\activate


### Linux / macOS


python3 -m venv .venv
source .venv/bin/activate




## 3. Install Required Packages


pip install pygame numpy torch torchvision matplotlib


# Project Structure


.
├── cat1/
├── bfs_dfs/
├── map_coloring/
├── mnist_classifier/
├── prolog_family_tree/
├── n_queens/
└── README.me

---

# Completed Tasks

# 1. Search and Optimization

## A* Search Algorithm

Implementation of the **A*** search strategy using the Romania map problem.

The algorithm combines:

* `g(n)` → Actual cost from the start node
* `h(n)` → Heuristic estimate to the goal
* `f(n) = g(n) + h(n)`

to efficiently determine the optimal path between nodes.

### Features
# Foundations of Artificial Intelligence

This repository contains practical implementations and experiments developed for the Foundations of AI.  
The projects demonstrate core AI concepts including:

- Search Algorithms
- Constraint Satisfaction Problems (CSP)
- Logic Programming
- Machine Learning
- Local Search Optimization

---

# Technologies Used

- Python 3.12
- Pygame
- NumPy
- PyTorch
- TorchVision
- Matplotlib
- Prolog

---

# Environment Setup

## 1. Clone the Repository

```bash
git clone <your-repository-link>
cd <repository-name>
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Required Packages

```bash
pip install pygame numpy torch torchvision matplotlib
```

---

# Project Structure

```
.
├── cat1/
├── bfs_dfs/
├── map_coloring/
├── mnist_classifier/
├── prolog_family_tree/
├── n_queens/
└── README.md
```

---

# Completed Tasks

## 1. Search and Optimization

### A* Search Algorithm

Implementation of the **A\*** search strategy using the Romania map problem.

The algorithm combines:

- `g(n)` → Actual cost from the start node
- `h(n)` → Heuristic estimate to the goal
- `f(n) = g(n) + h(n)`

to efficiently determine the optimal path between nodes.

#### Features

- Priority queue based exploration
- Heuristic-guided pathfinding
- Optimal route generation
- Romania map simulation

---

### Breadth-First Search (BFS)

Implementation of the **Breadth-First Search** algorithm for graph traversal.

#### Features

- Explores nodes level-by-level
- Guarantees shortest path in unweighted graphs
- Displays full traversal path

---

### Depth-First Search (DFS)

Implementation of the **Depth-First Search** algorithm.

#### Features

- Explores deep paths before backtracking
- Recursive/stack-based traversal
- Displays search path to goal node

---

## 2. Constraint Satisfaction Problems (CSP)

### Australia Map Coloring

A CSP implementation that assigns colors to Australian regions while ensuring no adjacent regions share the same color.

#### Constraints

- Adjacent regions must have different colors
- Uses only:
  - Red
  - Green
  - Blue

---

### Nairobi Sub-County Map Coloring

An advanced CSP implementation applied to the **17 sub-counties of Nairobi**.

#### Objectives

- Minimize the number of colors used
- Ensure no neighboring sub-counties share the same color
- Demonstrate graph-coloring optimization techniques

---

## 3. Machine Learning

### MNIST Digit Classification

A machine learning model trained using the **MNIST handwritten digit dataset**.

#### Features

- Downloads and preprocesses dataset
- Neural network training using PyTorch
- Digit prediction from 0–9
- Accuracy evaluation and visualization

#### Technologies

- PyTorch
- TorchVision
- NumPy
- Matplotlib

---

## 4. Logic Programming (Prolog)

### Family Tree Expert System

A Prolog-based knowledge system representing family relationships.

#### Supported Relationships

- Parent
- Child
- Grandparent
- Grandchild
- Cousin
- Uncle
- Aunt

#### Concepts Demonstrated

- Facts
- Rules
- Logical inference
- Query-based reasoning

---

## 5. CAT 1 Tasks

Answers and implementations for CAT 1, covering:

- BFS and DFS search with annotated path output
- A* search strategy
- Truth table analysis (`P ∧ Q → ¬R`)
- Vacuum cleaner reflex agent
- PEAS and PAGE analysis for a DNA Genomic Sequencing System

---

## 6. N-Queens with Hill Climbing

A visual implementation of the **N-Queens Problem** using the **Hill Climbing** local search algorithm with Pygame visualization.

### Algorithm Overview

The system attempts to minimize the number of queen conflicts on the chessboard.

A conflict occurs when queens attack each other:

- Horizontally
- Vertically
- Diagonally

The algorithm iteratively moves queens to positions with fewer conflicts until an optimal or near-optimal solution is found.

### Visualization Features

- Real-time chessboard rendering
- Animated queen movement
- Conflict minimization display
- Local search optimization visualization

### Sample Code Snippet

```python
import pygame
import random

def get_conflicts(board):
    conflicts = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                conflicts += 1

    return conflicts
```
* Priority queue based exploration
* Heuristic-guided pathfinding
* Optimal route generation
* Romania map simulation

---

## Breadth-First Search (BFS)

Implementation of the **Breadth-First Search** algorithm for graph traversal.

### Features

* Explores nodes level-by-level
* Guarantees shortest path in unweighted graphs
* Displays full traversal path

---

## Depth-First Search (DFS)

Implementation of the **Depth-First Search** algorithm.

### Features

* Explores deep paths before backtracking
* Recursive/stack-based traversal
* Displays search path to goal node

---

# 2. Constraint Satisfaction Problems (CSP)

## Australia Map Coloring

A CSP implementation that assigns colors to Australian regions while ensuring no adjacent regions share the same color.

### Constraints

* Adjacent regions must have different colors
* Uses only:

  * Red
  * Green
  * Blue

---

## Nairobi Sub-County Map Coloring

An advanced CSP implementation applied to the **17 sub-counties of Nairobi**.

### Objectives

* Minimize the number of colors used
* Ensure no neighboring sub-counties share the same color
* Demonstrate graph-coloring optimization techniques

---

# 3. Machine Learning

## MNIST Digit Classification

A machine learning model trained using the **MNIST handwritten digit dataset**.

### Features

* Downloads and preprocesses dataset
* Neural network training using PyTorch
* Digit prediction from 0–9
* Accuracy evaluation and visualization

### Technologies

* PyTorch
* TorchVision
* NumPy
* Matplotlib

---

# 4. Logic Programming (Prolog)

## Family Tree Expert System

A Prolog-based knowledge system representing family relationships.

### Supported Relationships

* Parent
* Child
* Grandparent
* Grandchild
* Cousin
* Uncle
* Aunt

### Concepts Demonstrated

* Facts
* Rules
* Logical inference
* Query-based reasoning

---

# Additional Feature — N-Queens with Hill Climbing

This project also includes a visual implementation of the **N-Queens Problem** using the **Hill Climbing** local search algorithm with Pygame visualization.

## Algorithm Overview

The system attempts to minimize the number of queen conflicts on the chessboard.

A conflict occurs when queens attack each other:

* Horizontally
* Vertically
* Diagonally

The algorithm iteratively moves queens to positions with fewer conflicts until an optimal or near-optimal solution is found.

---

## Visualization Features

* Real-time chessboard rendering
* Animated queen movement
* Conflict minimization display
* Local search optimization visualization

---

## Sample Code Snippet

```python
import pygame
import random

def get_conflicts(board):
    conflicts = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                conflicts += 1

    return conflicts
```

---







