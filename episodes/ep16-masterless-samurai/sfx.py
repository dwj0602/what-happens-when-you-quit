# FILE: sfx.py
MUSIC = "history"

def cues(m):
    m.put(m.whoosh(), 0.05)
    m.put(m.boom(), m.L('intro', 1))
    m.put(m.ding(), m.L('c1', 2))
    m.put(m.boom(), m.L('c2', 1))
    m.put(m.whoosh(), m.L('c3', 2))
    m.put(m.ding(), m.L('c4', 3))
    m.put(m.ding(), m.L('c5', 2))
    m.put(m.boom(), m.L('c6', 1))
    m.put(m.whoosh(), m.L('c7', 2))
    m.put(m.ding(), m.L('c8', 3))
    m.put(m.boom(), m.L('outro', 0))
