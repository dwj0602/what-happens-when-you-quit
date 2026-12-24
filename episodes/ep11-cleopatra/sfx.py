# FILE: sfx.py
"""Sound effect cues for Episode 11: Your Life As Cleopatra."""
MUSIC = "history"

def cues(m):
    m.put(m.whoosh(), 0.05)
    m.put(m.boom(), m.L('c1', 0))
    m.put(m.ding(), m.L('c1', 3))
    m.put(m.whoosh(), m.L('c2', 0))
    m.put(m.boom(), m.L('c2', 4))
    m.put(m.whoosh(), m.L('c3', 0))
    m.put(m.ding(), m.L('c3', 3))
    m.put(m.whoosh(), m.L('c4', 0))
    m.put(m.boom(), m.L('c4', 4))
    m.put(m.whoosh(), m.L('c5', 0))
    m.put(m.ding(), m.L('c5', 3))
    m.put(m.whoosh(), m.L('c6', 0))
    m.put(m.boom(), m.L('c6', 4))
    m.put(m.whoosh(), m.L('c7', 0))
    m.put(m.ding(), m.L('c7', 3))
    m.put(m.whoosh(), m.L('outro', 0))
