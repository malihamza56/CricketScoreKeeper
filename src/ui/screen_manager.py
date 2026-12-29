class ScreenManager:

    def __init__(self, container):

        self.container = container
        self.current_screen = None

    def show_screen(self, screen_class, **kwargs):

        if self.current_screen is not None:
            self.current_screen.frame.destroy()

        self.current_screen = screen_class(
            self.container,
            **kwargs
        )