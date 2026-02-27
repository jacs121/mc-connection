from javascript import require, On, off
from simple_chalk import chalk
from .vectors import *
import time

mineflayer = require("mineflayer")

class MCBot:
    def __init__(self, bot_name: str, host="localhost", port=25565, version=None,
                 reconnect=True, username=None, password=None):
        """
        bot_name: display name / default for offline mode
        username/password: for online-mode servers (Mojang / Microsoft)
        """
        self.__bot_name__ = bot_name
        self.__host__ = host
        self.__port__ = port
        self.__version__ = version
        self.__reconnect__ = reconnect
        self.__bot__ = None
        self._on_login = None
        self._on_spawn = None
        self._on_end = None
        self._auth_failed = False  # flag to track auth issues
        self.__username__ = username
        self.__password__ = password
        self.start_bot()

    @property
    def bot(self):
        return self.__bot__

    def log(self, msg):
        print(f"[{self.__bot_name__}] {msg}")

    def start_bot(self):
        auth_options = {}
        if self.__username__ and self.__password__:
            auth_options["username"] = self.__username__
            auth_options["password"] = self.__password__
        else:
            auth_options["username"] = self.__bot_name__  # offline mode

        self.__bot__ = mineflayer.createBot({
            "host": self.__host__,
            "port": self.__port__,
            "version": self.__version__,
            **auth_options,
            "hideErrors": False
        })
        self._auth_failed = False
        self.__register_events__()

    def __register_events__(self):
        self._on_login = On(self.__bot__, "login")(lambda *args: self.on_login(*args))
        self._on_spawn = On(self.__bot__, "spawn")(lambda *args: self.on_spawn(*args))
        self._on_kicked = On(self.__bot__, "kicked")(lambda *args: self.on_kicked(*args))
        self._on_messageStr = On(self.__bot__, "messagestr")(lambda *args: self.on_messageStr(*args))
        self._on_end = On(self.__bot__, "end")(lambda *args: self.on_end(*args))

    def on_login(self, this):
        sock = self.__bot__._client.socket
        self.log(chalk.green(
            f"Logged in to {sock.server if sock.server else sock._host}"
        ))
    
    def on_kicked(self, *args):
        self.log(f"[{self.__username__}] kicked from server")
    
    def on_messageStr(self, this, message, messagePosition, jsonMsg, sender, verified=None):
        self.log(message)

    def on_spawn(self, *args):
        self.log(chalk.cyan("Spawned successfully"))

    def on_end(self, *args):
        reason = args[0] if args else "unknown"

        # Detect auth issues
        if "invalid session" in str(reason).lower():
            self._auth_failed = True
            self.__reconnect__ = False  # disable auto-reconnect
            self.log(chalk.redBright(
                f"Authentication failed: {reason}. Bot will not reconnect."
            ))
            return

        self.log(chalk.red(f"Disconnected: {reason}"))

        # Unregister event listeners
        if self._on_login: off(self.__bot__, "login", self._on_login)
        if self._on_spawn: off(self.__bot__, "spawn", self._on_spawn)
        if self._on_end: off(self.__bot__, "end", self._on_end)

        if self.__reconnect__:
            self.log(chalk.cyanBright(f"Reconnecting..."))
            self.start_bot()

    # ================= ACTIONS =================
    def jump(self):
        self.__bot__.setControlState("jump", True)

    def runForward(self):
        self.bot.setControlState("forward", True)
        self.bot.setControlState("sprint", True)
        self.bot.waitForTicks(5)

    def clearAction(self):
        self.__bot__.clearControlStates()

    @property
    def position(self):
        p = self.__bot__.entity.position
        return Vector3(p["x"], p["y"] + 1, p["z"])