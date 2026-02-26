import MCconnect
# Run function that starts the bot(s)
bot = MCconnect.MCBot("bot1")

def messagestr(self: MCconnect.MCBot, this, message, messagePosition, jsonMsg, sender, verified=None):
        if messagePosition == "chat":
            if "quit" in message:
                self.bot.chat("Goodbye!")
                self.reconnect = False
                this.quit()
            elif "look at me" in message:
                # Find all nearby players
                local_players = self.bot.players

                # Search for our specific player
                for el in local_players:
                    player_data = local_players[el]
                    if player_data["uuid"] == sender:
                        vec3_temp = local_players[el].entity.position
                        player_location = MCconnect.Vector3(
                            vec3_temp["x"], vec3_temp["y"] + 1, vec3_temp["z"]
                        )

                # Feedback
                if player_location:
                    self.log(MCconnect.chalk.magenta(player_location))
                    self.bot.lookAt(player_location)
                    if self.position[1] == player_location[1]:
                        self.runForward()
                        self.clearAction()
                    else:
                        self.jump()
                        self.runForward()
                        self.clearAction()
                else:
                    self.log(f"Player not found.")

bot.on_messageStr = messagestr