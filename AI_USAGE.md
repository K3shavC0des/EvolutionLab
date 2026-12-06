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

- Reviewed the simulation and advised finishing feeding, energy drain, and starvation before starting food sensing. Suggested three manual checks covering energy gain, two animals sharing a food collision, and starvation.
- Organized startup defaults in `SETTINGS.py` and wired them into `Animal.py`, `Food.py`, and `main.py`.
- Fixed the read-only, self-referencing energy property in `Animal.py`. Updated `Movement.py` to avoid removing the same animal twice and to iterate over a copy while animals can die.
- Standardized names in the Python source. Changed automatic spawn names to use a shared counter in `Animal.py` instead of the number of animals still alive. Explained how both startup animals and newborns take the next number.
- Explained how to track parent and child generation numbers, run several small simulation updates per frame at higher speeds, and use a separate Matplotlib window for population and generation graphs. These were planning suggestions.

**Use and verification**

The student reported completing feeding and energy drain, then said the survival checks were good. Codex separately ran headless Pygame checks for startup, energy changes, starvation, the direction toggle, feeding, birth, and naming after an animal dies.
