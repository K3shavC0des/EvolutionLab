# EvolutionLab AI-use log

## 2026-12-04 | Local Git setup

**Prompt excerpt**

> maek the local clone please

**AI assistance** — ChatGPT cloned the empty EvolutionLab repository into `C:/Users/kesha/Projects/EvolutionLab`, outside OneDrive. It checked the repo path, GitHub remote, and local branch status.

**Use and verification** — Student follow-through not yet documented.

## 2026-12-04 | Choosing the first simulation milestone

**Prompt**

> ok what should I start with creating 

**AI assistance** — ChatGPT suggested starting with a Pygame window and creatures that move, eat, and use energy. It proposed adding reproduction and inherited speed variation afterward, with faster creatures using more energy. This was planning advice.

**Use and verification** — Student follow-through not yet documented.

## 2026-12-04 | Setting up the AI-use log

**Prompt**

> ok since we have to show AI usage make a skill that takes my prompt and detials and adds it to a pdf or somewher with storage and keep it stored for later 

**AI assistance** — ChatGPT created the `ai-use-log` skill and started this Markdown log with the project's Git setup and simulation planning exchanges.

**Use and verification** — Student follow-through not yet documented.

## 2026-12-04 | Animal class review

**Prompt excerpt**

> is that ok, please review and tell me what I should ad

**AI assistance** — I wrote the original Animal class and asked ChatGPT to review it. ChatGPT explained bugs, properties, and Pygame methods, and provided suggested code revisions using my existing style.

**Use and verification** — I shared updated versions for feedback. Runtime testing has not been documented.


## 2026-12-04 | Background and animal visuals

**Prompt excerpt**

> make very simple character models for the backround and the animal just so it isnt ugly

**AI assistance**

- Created a simple meadow background in `Background.py`.
- Created a simple tan animal drawing with ears, eyes, and a muzzle in `Animal.py`.

## 2026-12-04 | Image rendering

> to make it more effiecnet can you make this into a picture and then render that instead?

ChatGPT converted the animal and background to PNG assets and updated rendering to use cached images. ChatGPT checked appearance, movement, and resizing. Student follow-through not yet documented.

## 2026-12-04 | Movement and debugging discussion

> then do a ai usage entry talking about what we discuseed

Discussed Animal instances, vector normalization, smooth orthogonal turning, map wrapping, direction lines, and W-key toggles. ChatGPT explained concepts, helped revise and test code, and split and pushed Git commits. I shared revised code for feedback; ChatGPT performed the runtime checks.

## 2026-12-06 | Survival, naming, and next milestones

**Prompt excerpts**

> what do i need to work on next

> please just add varibales for the init values for whatever u think in the settings and organize it

> i only have 5 days to finsih this what should i get done today?

> can you please help me fix this:

> ok i did 1 and 2, how do i do 3

> ok thanks, but i meant the naming when the animals are spawned

> what about generations? and faster simulations and GUI, i want to be able to have windows for the graphs and currently i don't know how to do that

**AI assistance**

- I asked ChatGPT what to prioritize with five days left. It suggested finishing the survival loop and gave me three checks for feeding, shared food, and starvation.
- I asked ChatGPT to organize the startup values. It moved defaults into `SETTINGS.py` and updated the code that uses them.
- I shared the energy traceback. ChatGPT removed the faulty property in `Animal.py` and fixed the movement loop so removing an animal would neither remove it twice nor skip the next one.
- I asked about naming. ChatGPT cleaned up Python identifiers, then changed the names assigned at spawn to use a shared counter. It explained why the counter gives new animals fresh names after a death.
- I asked how to add generations, faster simulation, and graph windows. ChatGPT outlined generation numbers, multiple updates per frame, and a separate Matplotlib window.

**Use and verification**

I added feeding and energy drain. After getting guidance on the three checks, I reported that the survival loop was working. ChatGPT separately ran headless Pygame checks for startup, energy changes, starvation, direction toggling, feeding, birth, and naming after a death.

## 2026-12-06 | Food sensing and steering

**Prompt excerpts**

> what do i do next today?

> ok why is my drawing not working?

> don't give me the code please please just teach me the math

> use like models in the chat to explain, but teach me what a dot product does from a math perspective so i can generalize this, i am in math 112

> i want to do it my way, look at my code and tell me the error

> still not wroking

**AI assistance**

- I asked how to detect the nearest food. ChatGPT suggested comparing distances within the animal's vision range, gave example code for selecting a target and drawing a line to it, and explained why drawing failed when no food was visible.
- I asked about the math behind steering. ChatGPT explained vector subtraction, the dot product, the 2D cross product, and how `atan2` turns the forward and sideways components into an angle. It made interactive chat models for projection and turn angles.
- I wrote my own steering logic in `Movement.py` and asked ChatGPT to review it. ChatGPT pointed out that `main.py` was passing the last food checked instead of the closest food, that my steering vector pointed away from the food, and that my timer delayed turns. It explained how to keep my approach of adding a small vector each frame and normalizing afterward.

**Use and verification**

I updated how the simulation selects and follows food and reported that I thought it was working. ChatGPT left the steering code edits to me and separately ran headless checks. The updated simulation started, and in a controlled test an animal facing right turned down toward food and reached eating range.
