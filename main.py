import MCconnect
from MCconnect.vectors import Vector3

bot = MCconnect.MCBot("bot1", port=25566)

def messagestr(this, message, messagePosition, jsonMsg, sender, verified=None):
    if messagePosition != "chat":
        return

    # quit command
    if "quit" in message:
        bot.bot.chat("Goodbye!")
        bot.__reconnect__ = False
        this.quit()
        return

    # look at me command
    if "look at me" in message:
        local_players = bot.bot.players
        player_location = None

        # Find the sender player
        for el in local_players:
            player_data = local_players[el]
            if player_data["uuid"] == sender and player_data.entity:
                vec3_temp = player_data.entity.position
                player_location = Vector3(vec3_temp["x"], vec3_temp["y"], vec3_temp["z"])
                break

        if player_location:
            bot.log(MCconnect.chalk.magenta(player_location))
            bot.bot.lookAt((player_location + Vector3(0, 1, 0)).jv3)
            # Simple movement logic
            if abs(bot.position.y - (player_location.y + 1)) < 0.5:
                if bot.position.distance_to(player_location) > 1:
                    bot.runForward()
            else:
                bot.jump()
                bot.runForward()
            bot.clearAction()
        else:
            bot.log("Player not found.")

# Hook into the existing event
bot.on_messageStr = messagestr