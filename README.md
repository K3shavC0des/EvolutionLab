# Evolution Simulation

[Watch the 88-second demo video](https://github.com/K3shavC0des/EvolutionLab/raw/refs/heads/main/demo.mp4) · [View the video on GitHub](demo.mp4)

Evolution Simulation is a Python desktop application that shows how food-seeking behavior can change across generations. Each animal uses a neural network to control its speed and direction. Animals that find enough food can reproduce, and their offspring inherit a copy of the network with random changes. Over time, animals that find food more easily can leave more offspring.

The setup menu lets you adjust the food supply, energy drain, vision radius and mutation chance between runs. A separate graph window shows the number of living animals and how much food is available.

The side-by-side comparison starts at **1:00**. In one run at 200x speed (seed 19), the 24 starting animals reached 2 of 288 targets (0.7%). After 20 simulated minutes, the 25 surviving descendants reached 78 of 300 (26%). Each network was tested separately with the same starting energy and direction, with five seconds to reach food 140 pixels away. The video shows four of the 12 directions tested.

## Features

- Adjust six starting conditions and restart from the setup menu.
- Watch animals locate food, move, reproduce and pass on their neural networks.
- Pause the simulation or change the speed from 1x to 200x.
- Track the population and food supply in a separate graph window.

## Run the simulation

Open PowerShell in the same folder as `main.py` and run these with Python 3.13. If you already have a `.venv` you can skip the first line.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pygame-ce pygame_gui numpy matplotlib
.\.venv\Scripts\python.exe main.py
```

Python 3.13.14 was used with `pygame-ce` 2.5.8, `pygame_gui` 0.6.14, NumPy 2.5.5, and Matplotlib 3.11.2. Pygame Community Edition is installed as `pygame-ce` and imported as `pygame`. A desktop session is needed for the simulation window and graph popup.

## Setup and controls

Adjust the sliders and select **Start**. Select **Defaults** to restore the values from `settings.py`.

| Setting | Default | Slider range | Step |
| --- | ---: | ---: | ---: |
| Starting animals | 24 | 8–40 | 4 |
| Starting food | 140 | 60–240 | 10 |
| Vision radius | 220 px | 100–340 px | 20 px |
| Food spawn rate | 2.8 pieces/s | 1.0–5.0 pieces/s | 0.2 pieces/s |
| Energy drain | 3.0 energy/s | 1.5–5.0 energy/s | 0.5 energy/s |
| Mutation chance | 25% | 5%–35% | 5 percentage points |

Both per-second rates use simulated time. Low food supply or high energy drain can lead to extinction. If the mutation chance is too high offspring can lose steering behavior that helped their parents find food.

| Control | What it does |
| --- | --- |
| **Pause / Play** | Freezes and resumes movement, energy drain, food spawning, and simulated time. |
| **Speed** | Runs 1–200 simulation updates per rendered frame. Higher speeds can reduce the frame rate. |
| **Graphs** | Opens a separate window with live population and available food plots. Closing it leaves the simulation running. |
| **Setup** | Ends the current run and returns to the setup menu with the previous slider values filled in. **Start** then creates a fresh population, food supply, and graph history. |
| **W** | Toggles direction lines for the animals currently alive. With the default settings, blue lines show movement direction and red lines connect animals to their selected food targets. The red target lines are drawn independently. |

For settings outside the menu, edit [settings.py](settings.py) before launching. This includes starting energy, nutrition per piece of food, maximum movement speed, mutation strength, and the neural network layout. The speed slider is available during a run, and a saved change to `SIMULATION_SPEED` in the file can also update the current speed.

## How the simulation works

### Food, energy, and reproduction

The world is 1,280 × 720 simulation pixels. The scene scales to fit the window, and animals wrap to the opposite edge when they cross a boundary. The initial animals start in the center with random movement directions and neural network parameters. Food spawns at random positions, both at the start and throughout the run.

An animal eats a piece of food when the distance between their centers is no greater than the sum of their radii. With the defaults, animals start with 70 energy, gain 25 from each piece, and lose 3 per simulated second. When an animal's energy rises above 100, it produces an offspring and its own energy drops to 50. Offspring start in the center with the configured starting energy. Animals are removed when their energy falls below zero.

The initial animals are generation 0 and their offspring are generation 1. Several generations can be alive at the same time. At birth, each of the parent's weight and bias arrays is copied. Each copied value independently has a 25% chance of receiving a normally distributed change with mean 0 and standard deviation 0.25. Those defaults are controlled separately by `MUTATION_RATE` and `MUTATION_STRENGTH`. Reproduction and survival determine which networks pass on their parameters.

### What an animal senses

Each update selects the nearest uneaten food inside the animal's vision radius. The network receives these four inputs in order.

| Input | Meaning |
| --- | --- |
| Food visible | 1 if a target is within range, otherwise 0. |
| Forward offset | How far the target lies ahead of or behind the animal, divided by its vision radius. |
| Sideways offset | How far the target lies to either side of the animal, divided by its vision radius. |
| Energy | The animal's current energy divided by 100, so 70 energy is represented as 0.7. |

The target offset is **food position minus animal position**. The dot product of that offset with the animal's unit movement direction gives the forward component. A second dot product uses the perpendicular direction `(-hy, hx)` to get the sideways component. This second calculation is equivalent to the signed 2D cross product of the unit direction and the offset. In Pygame's screen coordinates, positive sideways means clockwise from the animal's current direction. For example, food below an animal facing right gives a positive sideways offset. If there's no food in range, both offsets are zero.

### How the network moves an animal

The current layout is `[4, 2]`. Four sensor inputs go directly into two output neurons. Each neuron takes a weighted sum of its inputs, adds a bias, and applies `tanh` to produce a value between −1 and 1.

| Output | Conversion | Result |
| --- | --- | --- |
| Turn | `turn_output * 120 * dt` | Rotates the animal's movement direction by up to 120 degrees per simulated second. Zero keeps it pointed the same way. |
| Speed | `(speed_output + 1) / 2 * max_speed` | Maps the output to 0–100% of maximum speed. An output of 0 gives half speed. |

The animal moves in the new direction by `speed * dt` pixels. With the default 60 updates per simulated second, each update advances simulated time by 1/60 of a second. Increasing the playback speed performs more of those same updates per frame. Food spawning and energy drain advance in each update, so they stay tied to simulated time as playback speed changes.

## Read the graphs and compare runs

**Population** counts living animals. **Food available** counts pieces currently on the map. Both plots sample once per simulated second and show up to the last five minutes of the current run. The plots show when food runs low or the population declines. To check for changes in steering, observe how the animals turn and move toward the food marked by the red lines. Population size alone gives no direct measure of steering accuracy.

For a short demonstration, start with the defaults and open **Graphs**. Increase the speed while the plots fill in. Pause to inspect the direction and target lines, then resume. Use **Setup** to start another run with just one slider changed. For example, compare the default 2.8 food pieces per simulated second with 1.4 at the same elapsed simulated time. Repeat each configuration a few times because the starting networks, food positions and mutations vary.

## Lessons Learned

One of the problems I ran into was figuring out why my network worked with some layer sizes and failed with others. I learned that each neuron needs one weight for every input it receives and one bias of its own. For example, going from three neurons to two takes two rows of three weights and two biases.

I also learned why the animal needs the position of the food relative to itself. Two animals can see the same piece of food but need to turn in different directions to reach it. Using the dot product and the 2D cross product helped me work out how far ahead and to the side the food was for each animal.

## Opportunities

- **More graphs.** Track average energy, births and deaths over time to help explain changes in population.
- **Epochs.** Add an optional mode that runs for a fixed amount of simulated time, then uses the animals that collected the most food to start the next round. This would make it easier to compare results between rounds.
- **Family trees.** Let the user select an animal and trace its parents and offspring across generations. This would show which families survived as the food supply changed.

## Wins

I'm most proud of writing the `create_neural_network` function. At first I had to enter the weights and biases by hand. Now I can pass in a list like `[4, 3, 2]` and the function generates the arrays for each layer. Working out how to do that helped me understand how the layers connect. It also made it easy to try different layouts before choosing `[4, 2]` for the simulation.

## Project files

| File | Responsibility |
| --- | --- |
| [main.py](main.py) | Opens the app, runs the simulation loop, handles food collisions and spawning, and records graph samples. |
| [gui.py](gui.py) | Builds the setup menu, playback controls, and Matplotlib popup. |
| [settings.py](settings.py) | Defines the defaults and the parameters used by each run. |
| [animal.py](animal.py) | Stores animal state and handles movement wrapping, energy, reproduction, and mutation. |
| [food.py](food.py) | Creates, draws, and removes food. |
| [movement.py](movement.py) | Computes the sensors and converts network outputs into motion. It also contains the `point_at_food` reference movement function. |
| [neural_network.py](neural_network.py) | Initializes weights and biases and evaluates the network layer by layer. |
| [background.py](background.py) and [assets](assets/) | Load the background and hold the images used in the simulation. |
| [AI_USAGE.md](AI_USAGE.md) | Records AI assistance used during project development. |

## Troubleshooting

- If imports fail, run both the install and launch commands with the same `.venv` interpreter. If an existing environment contains the regular `pygame` package, remove it with `-m pip uninstall pygame` using that interpreter, then reinstall `pygame-ce`. The packages share the `pygame` import name.
- If **Graphs** opens no window, check that Matplotlib has an interactive desktop backend. On Windows, a Python installation with Tk support can use `TkAgg`.
- If the controls respond slowly at high speeds, move the slider down. Each frame waits for its scheduled simulation updates, and more animals and food increase the work involved in finding targets.
