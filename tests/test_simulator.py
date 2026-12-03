from presidential_simulator import states, simulate_election, simulate_states
def test_electoral_votes():
    dem_ev, rep_ev = simulate_election(states)
    assert dem_ev + rep_ev == 538
def test_state_percent():
    dem_poll, rep_poll = simulate_states(states, "Alaska")
    assert round(dem_poll + rep_poll, 1) == 100
def test_election_result():
    result = simulate_election(states)
    assert isinstance(result[0], int)
    assert isinstance(result[1], int)
    assert result[0] >= 0
    assert result[1] >= 0
