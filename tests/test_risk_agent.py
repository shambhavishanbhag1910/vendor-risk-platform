from src.agents.risk_agent import classify_risk

def test_classify_risk():
    assert classify_risk(20)=='Low'
    assert classify_risk(50)=='Medium'
    assert classify_risk(75)=='High'
    assert classify_risk(90)=='Critical'
