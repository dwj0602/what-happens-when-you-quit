# FILE: sfx.py
"""Audio cues for Episode 15: Your Life As a Plague Doctor in 1348."""
MUSIC = "history"

def cues(m):
    m.put(m.whoosh(), 0.05)
    m.put(m.boom(), m.L('intro', 1))
    m.put(m.whoosh(), m.L('c1', 1))
    m.put(m.ding(), m.L('c1', 5))
    m.put(m.boom(), m.L('c2', 2))
    m.put(m.ding(), m.L('c3', 3))
    m.put(m.whoosh(), m.L('c4', 2))
    m.put(m.boom(), m.L('c5', 1))
    m.put(m.ding(), m.L('c6', 3))
    m.put(m.whoosh(), m.L('c7', 2))
    m.put(m.ding(), m.L('c8', 3))
    m.put(m.whoosh(), m.L('outro', 0))
    m.put(m.boom(), m.L('outro', 1))
