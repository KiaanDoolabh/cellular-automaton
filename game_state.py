class GameState:
    #Initialize in setup state
    def __init__(self):
        self.state = "SETUP"
    def is_running(self):
        return self.state == "RUNNING"
    def is_paused(self):
        return self.state == "PAUSED"
    def is_setup(self):
        return self.state == "SETUP"
    def start(self):
        if self.state == "SETUP":
            self.state ="RUNNING"
    def pause(self):
        if self.state == "RUNNING":
            self.state = "PAUSED"
    def resume(self):
        if self.state == "PAUSED":
            self.state = "RUNNING"
    def stop(self):
        self.state = "STOPPED"
    def __repr__(self):
        return("Game State: ", self.state)