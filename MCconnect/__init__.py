from javascript import require, On, off
from simple_chalk import chalk
from .vectors import *

mineflayer = require("mineflayer")

class MCBot:
    def __init__(self, bot_name: str, host: str = "localhost", port: int = 1024, reconnect: bool = True):
        self.__bot_name__ = bot_name
        self.__host__ = host
        self.__port__ = port
        self.__reconnect__ = reconnect
        self.start_bot()

    def log(self, msg):
        print(f"[{self.__bot_name__}] {msg}")
    
    @property
    def bot(self):
        return bot

    def start_bot(self):
        self.__bot__ = mineflayer.createBot({
            "username": self.__bot_name__,
            "host": self.__host__,
            "port": self.__port__,
            "hideErrors": False,
        })
        self.__register_events__()

    # ================= EVENTS =================
    def __register_events__(self):
        self._on_login = On(self.__bot__, "login")(lambda this: self.on_login(this))
        self._on_spawn = On(self.__bot__, "spawn")(lambda this: self.on_spawn(this))
        self._on_kicked = On(self.__bot__, "kicked")(lambda this: self.on_kicked(this))
        self._on_messageStr = On(self.__bot__, "messagestr")(lambda this, message, messagePosition, jsonMsg, sender, verified: self.on_messageStr(this, message, messagePosition, jsonMsg, sender, verified))
        self._on_end = On(self.__bot__, "end")(lambda this, reason: self.on_end(this, reason))

    def on_login(self, this):
        sock = self.__bot__._client.socket
        self.log(chalk.green(
            f"Logged in to {sock.server if sock.server else sock._host}"
        ))

    def on_spawn(self, this):
        self.log(chalk.cyan("Spawned successfully"))

    def on_kicked(self, this, reason, loggedIn):
        if loggedIn:
            self.log(chalk.redBright(f"Kicked: {reason}"))

    def on_messageStr(self, this, message, messagePosition, jsonMsg, sender, verified=None):
        pass

    def on_end(self, this, reason):
        self.log(chalk.red(f"Disconnected: {reason}"))

        off(self.__bot__, "login", self.on_login)
        off(self.__bot__, "spawn", self.on_spawn)
        off(self.__bot__, "kicked", self.on_kicked)
        off(self.__bot__, "messagestr", self.on_messageStr)
        off(self.__bot__, "end", self.on_end)

        if self.__reconnect__:
            self.log(chalk.cyanBright("Reconnecting..."))
            self.start_bot()

    # ================= ACTIONS =================

    def jump(self):
        self.__bot__.setControlState("jump", True)

    def runForward(self):
        self.__bot__.setControlState("forward", True)
        self.__bot__.setControlState("sprint", True)

    def clearAction(self):
        self.__bot__.clearControlStates()

    @property
    def position(self):
        p = self.__bot__.entity.position
        return Vector3(p["x"], p["y"] + 1, p["z"])


# Start bot
bot = MCBot("jumper-bot")