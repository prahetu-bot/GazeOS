class GazeMapper:

    def __init__(self):

        self.screen_width = 1200
        self.screen_height = 700

        self.cursor_x = self.screen_width / 2
        self.cursor_y = self.screen_height / 2

        # Cursor smoothing (0 = frozen, 1 = instant)
        self.smoothing = 0.18

    def map(self, iris, frame_size):

        # No face detected
        if iris is None:
            return int(self.cursor_x), int(self.cursor_y)

        frame_w, frame_h = frame_size

        iris_x, iris_y = iris

        # Convert webcam coordinates to screen coordinates
        target_x = (iris_x / frame_w) * self.screen_width
        target_y = (iris_y / frame_h) * self.screen_height

        # Exponential smoothing
        self.cursor_x += (target_x - self.cursor_x) * self.smoothing
        self.cursor_y += (target_y - self.cursor_y) * self.smoothing

        return int(self.cursor_x), int(self.cursor_y)
