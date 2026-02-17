#0-Dead, 1-Alive
class Cell:
    def __init__(self, state=0):
        self,state = state
        self.next_state = state

    def compute_next_state(self, live_neighbors, birth_rules, survival_rules):
        #If the cell is alive
        if self.state == 1:
            #Based on number of neighbors and survival rules determine next state
            if live_neighbors in survival_rules:
                self.next_state = 1
            else:
                self.next_state = 0
        #If cell is dead
        else:
            if live_neighbors in birth_rules:
                self.next_state = 1
            else:
                self.next_state = 0
    def advance(self):
        #Move cell to its next state
        self.state = self.next_state
    
    def switch(self):
        #If cell is switching from dead/alive
        if self.state == 1:
            self.state = 0
        else: 
            self.state = 1
    def __repr__(self):
        return("Cell:", self.state)
    

    

    