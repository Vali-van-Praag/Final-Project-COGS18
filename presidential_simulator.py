import random
states = {
    "Alabama": {
        "dem_poll": 39, 
        "rep_poll": 61,
        "ev": 9
    },
    "Alaska": {
        "dem_poll": 47, 
        "rep_poll": 53,
        "ev": 3
    },
    "Arizona": {
        "dem_poll": 52, 
        "rep_poll": 48,
        "ev": 11
    },
    "Arkansas": {
        "dem_poll": 42, 
        "rep_poll": 58,
        "ev": 6
    },
    "California": {
        "dem_poll": 65, 
        "rep_poll": 35,
        "ev": 54
    },
    "Colorado": {
        "dem_poll": 57, 
        "rep_poll": 43,
        "ev": 10
    },
    "Connecticut": {
        "dem_poll": 62, 
        "rep_poll": 38,
        "ev": 7
    },
    "Delaware": {
        "dem_poll": 60, 
        "rep_poll": 40,
        "ev": 3
    },
    "District of Columbia": {
        "dem_poll": 93, 
        "rep_poll": 7,
        "ev": 3
    },
    "Florida": {
        "dem_poll": 48, 
        "rep_poll": 52,
        "ev": 30
    },
    "Georgia": {
        "dem_poll": 51.5, 
        "rep_poll": 48.5,
        "ev": 16
    },
    "Hawaii": {
        "dem_poll": 66, 
        "rep_poll": 34,
        "ev": 4
    },
    "Idaho": {
        "dem_poll": 36, 
        "rep_poll": 64,
        "ev": 4
    },
    "Illinois": {
        "dem_poll": 61, 
        "rep_poll": 39,
        "ev": 19
    },
    "Indiana": {
        "dem_poll": 45, 
        "rep_poll": 55,
        "ev": 11
    },
    "Iowa": {
        "dem_poll": 49, 
        "rep_poll": 51,
        "ev": 6
    },
    "Kansas": {
        "dem_poll": 46, 
        "rep_poll": 54,
        "ev": 6
    },
    "Kentucky": {
        "dem_poll": 38, 
        "rep_poll": 62,
        "ev": 8
    },
    "Louisiana": {
        "dem_poll": 45, 
        "rep_poll": 55,
        "ev": 8
    },
    "Maine": {
        "dem_poll": 57, 
        "rep_poll": 43,
        "ev": 4
    },
    "Maryland": {
        "dem_poll": 67, 
        "rep_poll": 33,
        "ev": 10
    },
    "Massachusetts": {
        "dem_poll": 68, 
        "rep_poll": 32,
        "ev": 11
    },
    "Michigan": {
        "dem_poll": 53, 
        "rep_poll": 47,
        "ev": 15
    },
    "Minnesota": {
        "dem_poll": 55, 
        "rep_poll": 45,
        "ev": 10
    },
    "Mississippi": {
        "dem_poll": 46, 
        "rep_poll": 54,
        "ev": 6
    },
    "Missouri": {
        "dem_poll": 43, 
        "rep_poll": 57,
        "ev": 10
    },
    "Montana": {
        "dem_poll": 41, 
        "rep_poll": 59,
        "ev": 4
    },
    "Nebraska": {
        "dem_poll": 42, 
        "rep_poll": 58,
        "ev": 5
    },
    "Nevada": {
        "dem_poll": 52, 
        "rep_poll": 48,
        "ev": 6
    },
    "New Hampshire": {
        "dem_poll": 57, 
        "rep_poll": 43,
        "ev": 4
    },
    "New Jersey": {
        "dem_poll": 58, 
        "rep_poll": 42,
        "ev": 14
    },
    "New Mexico": {
        "dem_poll": 56, 
        "rep_poll": 44,
        "ev": 5
    },
    "New York": {
        "dem_poll": 61, 
        "rep_poll": 39,
        "ev": 28
    },
    "North Carolina": {
        "dem_poll": 51, 
        "rep_poll": 49,
        "ev": 16
    },
    "North Dakota": {
        "dem_poll": 35, 
        "rep_poll": 65,
        "ev": 3
    },
    "Ohio": {
        "dem_poll": 48, 
        "rep_poll": 52,
        "ev": 17
    },
    "Oklahoma": {
        "dem_poll": 37, 
        "rep_poll": 63,
        "ev": 7
    },
    "Oregon": {
        "dem_poll": 60, 
        "rep_poll": 40,
        "ev": 8
    },
    "Pennsylvania": {
        "dem_poll": 52, 
        "rep_poll": 48,
        "ev": 19
    },
    "Rhode Island": {
        "dem_poll": 63, 
        "rep_poll": 37,
        "ev": 4
    },
    "South Carolina": {
        "dem_poll": 46, 
        "rep_poll": 54,
        "ev": 9
    },
    "South Dakota": {
        "dem_poll": 38, 
        "rep_poll": 62,
        "ev": 3
    },
    "Tennessee": {
        "dem_poll": 43, 
        "rep_poll": 57,
        "ev": 11
    },
    "Texas": {
        "dem_poll": 47, 
        "rep_poll": 53,
        "ev": 40
    },
    "Utah": {
        "dem_poll": 46, 
        "rep_poll": 54,
        "ev": 6
    },
    "Vermont": {
        "dem_poll": 69, 
        "rep_poll": 31,
        "ev": 3
    },
    "Virginia": {
        "dem_poll": 57, 
        "rep_poll": 43,
        "ev": 13
    },
    "Washington": {
        "dem_poll": 62, 
        "rep_poll": 38,
        "ev": 12
    },
    "West Virginia": {
        "dem_poll": 35, 
        "rep_poll": 65,
        "ev": 4
    },
    "Wisconsin": {
        "dem_poll": 52, 
        "rep_poll": 48,
        "ev": 10
    },
    "Wyoming": {
        "dem_poll": 36, 
        "rep_poll": 64,
        "ev": 3
    }
}


def simulate_election(states):
    
    """
    Runs nation wide presidential elections using randomized 
    polling errors through the function random.
    
    Parameters
    ------------------
    states : dict
        This dictionary includes nested dictionaries 
        for each state and its polling. 
    
     
    Returns
    ------------------
    tuple of int
        Returns a tuple of the Democrat 
        and Republican electoral votes.
    """
    
    #initializes the counter for how many electoral votes each party has
    dem_ev = 0
    rep_ev = 0
    national_error = random.gauss(0, 3)
    for state in states:
        dem_poll = states[state]["dem_poll"]
        rep_poll = states[state]["rep_poll"]
        ev = states[state]["ev"]
        state_error = random.gauss(0, 2)
        distribution = national_error + state_error
        #adjusts the state result to polling error at both state and national level
        dem_poll = dem_poll + (distribution / 2)
        rep_poll = rep_poll - (distribution / 2)
        # adds the states electoral votes to the winning parties total
        if dem_poll > rep_poll:
            dem_ev = dem_ev + ev
        elif rep_poll > dem_poll:
            rep_ev = rep_ev + ev

    return dem_ev, rep_ev
 
def simulate_states(states, state):
    
    """
    Runs state wide elections using randomized polling
    errors through the function random.
    
    Parameters
    ------------------
    states : dict
        This dictionary includes nested dictionaries 
        for each state and its polling. 
    state : str
        This input selects and sources from the states dictionary 
        for a specific state the user inputs.
        
    Returns
    ------------------
    tuple of float
        Returns a tuple of the Democrat and Republican
        percentages of the vote.
    """
    
    # sets each parties initial value equal to states that belong in the "states" dictionary
    dem_poll = states[state]["dem_poll"]
    rep_poll = states[state]["rep_poll"]
    # sets random state and national polling error
    national_error = random.gauss(0, 3)
    state_error = random.gauss(0, 2)
    distribution = national_error + state_error
    #adjusts the state result to polling error at both state and national level
    dem_poll = round(dem_poll + (distribution / 2), 2)
    rep_poll = round(rep_poll - (distribution / 2), 2)
    
        
    
    return dem_poll, rep_poll


def monte_carlo_states(states, state, simulations):
    
    """
    Runs presidential elections like the national function, but delivers 
    the results of a state the user inputs. This function is designed to see 
    who the winning party of a state is across x amount of simulations.
    
    Parameters
    ------------------
    states : dict
        This dictionary includes nested dictionaries for each state and its polling. 
    state : str
        This input selects and sources from the states dictionary
        for a specific state the user inputs.
    simulations : int
        The number of times the election is simulated.
        
    Returns
    ------------------
    str
        A summary that identifies the winning party, the percentage 
        of the simulations that they won, and the average percentage 
        of the vote they received.
    """
    
    #initializes variables for the percentage of the vote and the amount of times each party won
    dem_total = 0
    rep_total = 0
    dem_counter = 0
    rep_counter = 0
    for x in range(simulations):
        result = simulate_states(states, state)
        dem_poll = result[0]
        dem_total += dem_poll
        rep_poll = result[1]
        rep_total += rep_poll
        if dem_poll > rep_poll:
            dem_counter += 1
        elif rep_poll > dem_poll:
            rep_counter += 1
    # calculates the average percentage of the vote across x amount of simulations
    dem_average = round((dem_total / simulations), 2)
    rep_average = round((rep_total / simulations), 2)
    # calculates the percentage of the simulations which each party won
    dem_won = round(((dem_counter / simulations) * 100), 2)
    rep_won = round(((rep_counter / simulations) * 100), 2)
    if dem_counter > rep_counter:
        return ("The Democrats are projected to win " 
                + str(state) + ". " + "They won approximately " 
                + str(dem_won) + "% of the simulations. They won " 
                + str(dem_average) + "% of the vote on average.") 
    elif rep_counter > dem_counter:
        return ("The Republicans are projected to win " 
                + str(state) + ". " + "They won approximately " 
                + str(rep_won) + "% of the simulations. They won " 
                + str(rep_average) + "% of the vote on average.") 
        
def monte_carlo_national(states, simulations):
    
    """
    Runs multiple presidential simulations to estimate
    what percent of the time each party wins and how 
    many electoral votes they usually get.
    
    Parameters
    ------------------
    states : dict
        This dictionary includes nested dictionaries 
        for each state and its polling. 
        Based on the party which wins the states electoral 
        votes are added to the winning party.
    simulations : int
        The number of times the presidential election is simulated.
        
    Returns
    ------------------
    str
        A summary that identifies the winning party, the percentage 
        of the simulations that they won, and the average electoral votes 
        they got across the simulations.
    """
    
    #initializes variables for electoral votes and the amount of times each party won
    dem_total = 0
    rep_total = 0
    dem_counter = 0
    rep_counter = 0
    for x in range(simulations):
        result = simulate_election(states)
        dem_ev = result[0]
        dem_total += dem_ev
        rep_ev = result[1]
        rep_total += rep_ev
        if dem_ev > rep_ev:
            dem_counter += 1
            
        elif rep_ev > dem_ev:
            rep_counter += 1
    # calculates the average electoral votes by each party across x amount of simulations
    dem_average = round((dem_total / simulations), 2)
    rep_average = round((rep_total / simulations), 2)
    # calculates the percentage of the simulations which each party won
    dem_won = round((dem_counter / simulations) * 100, 2)
    rep_won = round((rep_counter / simulations) * 100, 2)
    
    if dem_counter > rep_counter:
        return ("The Democrats are projected to win the presidency." + 
                " They won approximately " + str(dem_won) 
                + "% of the simulations. They won " 
                + str(dem_average) + " electoral votes on average.") 
    elif rep_counter > dem_counter:
        return ("The Republicans are projected to win the presidency." +
                " They won approximately " + str(rep_won) 
                + "% of the simulations. They won " 
                + str(rep_average) + " electoral votes on average.")  

    
