# https://www.pygame.org/docs/ref/joystick.html


class JOY_MAP:
    def __init__(self):
        self.A = 0
        self.B = 1
        self.X = 2
        self.Y = 3
        self.LB = 4
        self.RB = 5
        self.BACK = 6
        self.START = 7
        self.LEFT_STICK_PRESS = 8
        self.RIGHT_STICK_PRESS = 9
        self.LEFT_STICK_X = 0
        self.LEFT_STICK_Y = 1
        self.RIGHT_STICK_X = 4
        self.RIGHT_STICK_Y = 3
        self.LEFT_TRIGGER = 2
        self.RIGHT_TRIGGER = 5


class JOY_MAP_xbox360(JOY_MAP):

    def __init__(self):
        super().__init__()
        self.key = "xbox360"
        self.name = "Xbox 360 Controller"
        self.config()

    def config(self):
        """
        Buttons:
            A Button        - Button 0
            B Button        - Button 1
            X Button        - Button 2
            Y Button        - Button 3
            Left Bumper     - Button 4
            Right Bumper    - Button 5
            Back Button     - Button 6
            Start Button    - Button 7
            L. Stick In     - Button 8
            R. Stick In     - Button 9
            Guide Button    - Button 10
        """
        self.A = 0
        self.B = 1
        self.X = 2
        self.Y = 3
        self.LB = 4
        self.RB = 5
        self.BACK = 6
        self.START = 7
        self.LEFT_STICK_PRESS = 8
        self.RIGHT_STICK_PRESS = 9
        self.LEFT_STICK_X = 0
        self.LEFT_STICK_Y = 1
        self.RIGHT_STICK_X = 4
        self.RIGHT_STICK_Y = 3
        self.LEFT_TRIGGER = 2
        self.RIGHT_TRIGGER = 5

        """
        Hat/D-pad:
            Down -> Up      - Y Axis
            Left -> Right   - X Axis

        Left Stick:
            Left -> Right   - Axis 0
            Up   -> Down    - Axis 1

        Right Stick:
            Left -> Right   - Axis 3
            Up   -> Down    - Axis 4

        Left Trigger:
            Out -> In       - Axis 2

        Right Trigger:
            Out -> In       - Axis 5
        """


class JOY_MAP_xbox360_v1(JOY_MAP):

    def __init__(self):
        super().__init__()
        self.key = "xbox360_v1"
        self.name = "XBOX 360 For Windows"
        self.config()

    def config(self):
        """
        Buttons:
            A Button        - Button 0
            B Button        - Button 1
            X Button        - Button 2
            Y Button        - Button 3
            Left Bumper     - Button 4
            Right Bumper    - Button 5
            Back Button     - Button 6
            Start Button    - Button 7
            L. Stick In     - Button 8
            R. Stick In     - Button 9
        """
        self.A = 0
        self.B = 1
        self.X = 2
        self.Y = 3
        self.LB = 4
        self.RB = 5
        self.BACK = 6
        self.START = 7
        self.LEFT_STICK_PRESS = 8
        self.RIGHT_STICK_PRESS = 9
        self.LEFT_STICK_X = 0
        self.LEFT_STICK_Y = 1
        self.RIGHT_STICK_X = 4
        self.RIGHT_STICK_Y = 3
        self.LEFT_TRIGGER = 2
        self.RIGHT_TRIGGER = 5

        """
         Left Stick:
            Left -> Right   - Axis 0
            Up   -> Down    - Axis 1

        Right Stick:
            Left -> Right   - Axis 4
            Up   -> Down    - Axis 3

        Left Trigger & Right Trigger:
            RT -> LT        - Axis 2

        """


class JOY_MAP_GAMESIR_T4N_Lite(JOY_MAP):

    def __init__(self):
        super().__init__()
        self.key = "xbox360"
        self.name = "Xbox 360 Controller"
        self.model = "Gamesir T4N Lite"
        self.config()

    def config(self):
        """
        Buttons:
            A Button        - Button 0
            B Button        - Button 1
            X Button        - Button 2
            Y Button        - Button 3
            Left Bumper     - Button 4
            Right Bumper    - Button 5
            Back Button     - Button 6
            Start Button    - Button 7
            L. Stick In     - Button 8
            R. Stick In     - Button 9
            Guide Button    - Button 10
        """
        self.A = 0
        self.B = 1
        self.X = 3
        self.Y = 2
        self.LB = 6
        self.RB = 7
        self.BACK = 10
        self.START = 11
        self.LEFT_STICK_PRESS = 13
        self.RIGHT_STICK_PRESS = 14
        self.LEFT_STICK_X = 0
        self.LEFT_STICK_Y = 1
        self.RIGHT_STICK_X = 4
        self.RIGHT_STICK_Y = 3
        self.LEFT_TRIGGER = 2
        self.RIGHT_TRIGGER = 5

        """
        Hat/D-pad:
            Down -> Up      - Y Axis
            Left -> Right   - X Axis

        Left Stick:
            Left -> Right   - Axis 0
            Up   -> Down    - Axis 1

        Right Stick:
            Left -> Right   - Axis 3
            Up   -> Down    - Axis 4

        Left Trigger:
            Out -> In       - Axis 2

        Right Trigger:
            Out -> In       - Axis 5
        """
