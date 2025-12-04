## Robot Pathfinding Simulator

An interactive **Robot Pathfinding Simulator** built with **Python 3 + Pygame**.  
It visualizes **BFS**, **Dijkstra**, and **A\*** algorithms on a 2D grid in real time, complete with step-by-step animation and cost heatmaps.

### Features

- **40x40 grid** in an **800x800 px** window.
- Interactive editing:
  - **Left Click**: place obstacle
  - **Right Click**: remove obstacle
  - **S key**: set Start node (next click chooses the cell)
  - **E key**: set End node (next click chooses the cell)
  - **1 key**: run **BFS**
  - **2 key**: run **Dijkstra**
  - **3 key**: run **A\*** search
  - **R key**: reset entire grid
- Real-time visualization of:
  - Visited nodes
  - Frontier / open set
  - Final reconstructed path
- **Heatmap rendering** for Dijkstra and A\*:
  - Lower cost (distance) → blue
  - Higher cost → red
  - Smooth gradient interpolation.

### Project Structure

```text
pathfinding_simulator/
  src/
    algorithms/
      bfs.py
      dijkstra.py
      a_star.py
    node.py
    grid.py
    main.py
  README.md
  requirements.txt
```

### Controls

- **Left Click**: place obstacle  
- **Right Click**: remove obstacle  
- **S**: set Start node (press `S`, then click a cell)  
- **E**: set End node (press `E`, then click a cell)  
- **1**: run **BFS** (unweighted shortest path)  
- **2**: run **Dijkstra** (weighted shortest path with cost heatmap)  
- **3**: run **A\*** (heuristic search with Manhattan distance + heatmap)  
- **R**: reset the entire grid (clears obstacles, start/end, and paths)  
- **ESC / Window close**: quit.

### How to Run

1. **Install dependencies** (preferably in a virtual environment):

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the simulator**:

   ```bash
   python src/main.py
   ```

3. A Pygame window will open. Use the controls above to place obstacles, set start/end, and run algorithms.

### Screenshots (placeholder)

- `docs/screenshots/bfs.png` – BFS exploring the grid  
- `docs/screenshots/dijkstra_heatmap.png` – Dijkstra cost heatmap  
- `docs/screenshots/astar_path.png` – A\* navigating around obstacles  

*(You can add your own screenshots into a `docs/screenshots/` folder and reference them here.)*

### Algorithm Overview

- **BFS (Breadth-First Search)**  
  - Uses a **queue**.  
  - Explores nodes level by level.  
  - On an unweighted grid (all edges cost 1), it guarantees the **shortest path in number of steps**.  

- **Dijkstra's Algorithm**  
  - Uses a **priority queue** sorted by current known distance from the start.  
  - Works with **non-negative edge costs**.  
  - In this simulator, each move costs `1`, so it behaves similarly to BFS but still builds a **full distance (cost) map**, which we use for the heatmap.

- **A\***  
  - Also uses a **priority queue**, but prioritizes nodes using:
    \[
    f(n) = g(n) + h(n)
    \]
    where \(g(n)\) is the cost from the start to node \(n\), and \(h(n)\) is the **Manhattan heuristic** (estimated cost to the goal).  
  - Tends to explore **much fewer nodes than Dijkstra** on large grids, making it more efficient while still guaranteeing an optimal path (with an admissible heuristic like Manhattan distance here).

### Heatmap Explanation

For **Dijkstra** and **A\***:

- Each visited cell keeps a **distance (cost)** value from the start.
- The simulator collects the minimum and maximum distance values of all visited nodes.
- Each node's cost is normalized into \([0, 1]\) and mapped into a **blue → red gradient**:
  - 0.0 → deep blue (low cost, close to start)
  - 1.0 → bright red (high cost, far from start)
- This makes it easy to see **how the wavefront of the algorithm expands** and where the cost increases.

### Why Pathfinding Matters in Robotics

In robotics, pathfinding is a **core capability**:

- Mobile robots must navigate through environments filled with **obstacles**, both static and dynamic.
- Algorithms like BFS, Dijkstra, and A\* underpin:
  - Robot navigation and route planning
  - Warehouse automation
  - Autonomous vehicles
  - Drone flight planning
- Being able to **visualize** these algorithms helps you:
  - Understand search strategies
  - See trade-offs between completeness, optimality, and efficiency
  - Build intuition that transfers to real robotic systems and more advanced planners (e.g., RRT, PRM, D\*).

### Why This Is Great for Your Portfolio

- **Demonstrates algorithmic understanding**: You showcase BFS, Dijkstra, and A\* with clear, working implementations.
- **Strong visualization**: Real-time animation, color-based state encoding, and cost heatmaps.
- **Interactive UI**: Custom grid editing, keyboard + mouse controls, and smooth Pygame rendering.
- **Clean, modular architecture**: Algorithms, grid logic, and main loop are organized into separate modules.
- **Easy to extend**: You can add:
  - Diagonal movement
  - Weighted terrain cells
  - Additional algorithms (Greedy Best-First, Jump Point Search, etc.)

Feel free to customize visuals, add UI elements, or integrate this simulator into larger robotics projects.


