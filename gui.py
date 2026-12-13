from dataclasses import replace

import pygame
import pygame_gui

from settings import FPS, MAX_INTERACTIVE_SPEED


TOOLBAR_HEIGHT = 62
HISTORY_SECONDS = 300

PANEL = (23, 38, 34)
CARD = (30, 49, 43)
BORDER = (59, 79, 71)
TEXT = (241, 246, 238)
WARNING = (255, 206, 133)

SETUP_FIELDS = (
    ("initial_animal_count", "Starting animals", tuple(range(8, 41, 4)), ""),
    ("initial_food_count", "Starting food", tuple(range(60, 241, 10)), ""),
    ("vision_range", "Vision radius", tuple(range(100, 341, 20)), " px"),
    ("food_spawn_rate", "Food spawn rate", tuple(i / 10 for i in range(10, 51, 2)), "/s"),
    ("energy_drain", "Energy drain", tuple(i / 2 for i in range(3, 11)), "/s"),
    ("mutation_rate", "Mutation chance", tuple(i / 100 for i in range(5, 36, 5)), "%"),
)


def draw_text(surface, font, text, position, color=TEXT):
    surface.blit(font.render(text, True, color), position)


def nearest_step(choices, value):
    return min(range(len(choices)), key=lambda step: abs(choices[step] - value))


def run_setup(screen, background, clock, defaults, previous):
    manager = pygame_gui.UIManager(screen.get_size())
    panel = pygame.Rect(0, 0, min(630, screen.get_width() - 24), min(420, screen.get_height() - 24))
    panel.center = screen.get_rect().center
    title_font = pygame.font.Font(None, 36)
    font = pygame.font.Font(None, 22)
    preview = pygame.transform.smoothscale(background, background.get_rect().fit(screen.get_rect()).size)
    preview_rect = preview.get_rect(center=screen.get_rect().center)
    shade = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
    shade.fill((13, 27, 22, 175))

    column_width = (panel.width - 70) // 2
    row_spacing = (panel.height - 183) // 3
    sliders = []
    for index, (name, label, choices, unit) in enumerate(SETUP_FIELDS):
        x = panel.x + 26 + (index // 3) * (column_width + 18)
        y = panel.y + 93 + (index % 3) * row_spacing
        default_step = nearest_step(choices, getattr(defaults, name))
        start_step = nearest_step(choices, getattr(previous, name))
        slider = pygame_gui.elements.UIHorizontalSlider(
            pygame.Rect(x, y + 21, column_width, 28),
            start_value=start_step,
            value_range=(0, len(choices) - 1),
            manager=manager,
        )
        sliders.append((slider, default_step, x, y, column_width))

    restore = pygame_gui.elements.UIButton(
        pygame.Rect(panel.right - 227, panel.bottom - 49, 92, 32), "Defaults", manager
    )
    start = pygame_gui.elements.UIButton(
        pygame.Rect(panel.right - 125, panel.bottom - 49, 99, 32), "Start", manager
    )

    while True:
        frame_dt = clock.tick(FPS) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            manager.process_events(event)
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element is restore:
                    for slider, default_step, *_ in sliders:
                        slider.set_current_value(default_step)
                elif event.ui_element is start:
                    values = {
                        name: choices[slider.get_current_value()]
                        for (name, _, choices, _), (slider, *_) in zip(SETUP_FIELDS, sliders)
                    }
                    return replace(defaults, **values)

        manager.update(frame_dt)
        screen.fill(PANEL)
        screen.blit(preview, preview_rect)
        screen.blit(shade, (0, 0))
        pygame.draw.rect(screen, PANEL, panel, border_radius=10)
        pygame.draw.rect(screen, BORDER, panel, width=1, border_radius=10)
        draw_text(screen, title_font, "Evolution Simulation", (panel.x + 26, panel.y + 21))
        for (_, label, choices, unit), (slider, _, x, y, width) in zip(SETUP_FIELDS, sliders):
            value = choices[slider.get_current_value()]
            value_text = f"{value * 100:g}%" if unit == "%" else f"{value:g}{unit}"
            draw_text(screen, font, label, (x, y))
            value_surface = font.render(value_text, True, TEXT)
            screen.blit(value_surface, (x + width - value_surface.get_width(), y))

        warning_y = panel.bottom - 104
        pygame.draw.rect(screen, CARD, (panel.x + 26, warning_y, panel.width - 52, 42), border_radius=6)
        draw_text(screen, font, "Low food or high drain can cause extinction.", (panel.x + 35, warning_y + 5), WARNING)
        draw_text(screen, font, "High mutation can disrupt steering.", (panel.x + 35, warning_y + 22), WARNING)
        manager.draw_ui(screen)
        pygame.display.flip()


def create_gui(window_size, manager, start_speed):
    slider_width = min(190, window_size[0] - 402)
    button = pygame_gui.elements.UIButton(
        pygame.Rect(14, 13, 76, 36), "Pause", manager
    )
    speed_slider = pygame_gui.elements.UIHorizontalSlider(
        relative_rect=pygame.Rect(102, 17, slider_width, 28),
        start_value=max(1, min(start_speed, MAX_INTERACTIVE_SPEED)),
        value_range=(1, MAX_INTERACTIVE_SPEED),
        manager=manager,
    )
    speed_label = pygame_gui.elements.UILabel(
        relative_rect=pygame.Rect(112 + slider_width, 13, 96, 36),
        text=f"Speed: {start_speed}x",
        manager=manager,
    )
    graphs_button = pygame_gui.elements.UIButton(
        pygame.Rect(218 + slider_width, 13, 80, 36), "Graphs", manager
    )
    setup_button = pygame_gui.elements.UIButton(
        pygame.Rect(308 + slider_width, 13, 80, 36), "Setup", manager
    )
    return button, speed_slider, speed_label, graphs_button, setup_button


class SimulationGraphs:
    def __init__(self):
        self.figure = None
        self.last_sample = None

    def open(self):
        if self.figure is not None:
            self.figure.show()
            return

        from matplotlib import pyplot
        from matplotlib.ticker import MaxNLocator

        self.figure, axes = pyplot.subplots(2, 1, sharex=True, figsize=(6.4, 4.8), layout="constrained")
        self.figure.canvas.manager.set_window_title("Evolution Simulation graphs")
        self.figure.canvas.mpl_connect("close_event", self.on_close)
        self.lines = []
        for axis, label, color in zip(axes, ("Population", "Food available"), ("#28765b", "#a56321")):
            axis.set_ylabel(label)
            axis.yaxis.set_major_locator(MaxNLocator(integer=True))
            axis.grid(axis="y", alpha=0.2)
            line, = axis.plot([], [], color=color, linewidth=1.8)
            self.lines.append(line)
        axes[-1].set_xlabel("Simulated time (s)")
        self.last_sample = None
        pyplot.show(block=False)

    def on_close(self, event):
        self.figure = None

    def update(self, history):
        if self.figure is None:
            return
        self.figure.canvas.flush_events()
        if self.figure is None or self.last_sample == history[-1]:
            return

        self.last_sample = history[-1]
        times, population, food = zip(*history)
        for line, values in zip(self.lines, (population, food)):
            line.set_data(times, values)
            line.axes.set_ylim(0, max(1, max(values) * 1.1))
        self.lines[-1].axes.set_xlim(times[0], max(times[0] + 10, times[-1]))
        self.figure.canvas.draw_idle()

    def close(self):
        if self.figure is not None:
            from matplotlib import pyplot

            pyplot.close(self.figure)
            self.figure = None
