# FILE: sfx.py
MUSIC = "history"

def cues(m):
    m.put(m.whoosh(), 0.05)
    m.put(m.boom(), m.L('c1', 0))
    m.put(m.ding(), m.L('c1', 4))
    m.put(m.whoosh(), m.L('c2', 0))
    m.put(m.ding(), m.L('c2', 5))
    m.put(m.boom(), m.L('c3', 0))
    m.put(m.ding(), m.L('c3', 5))
    m.put(m.whoosh(), m.L('c4', 0))
    m.put(m.boom(), m.L('c5', 0))
    m.put(m.ding(), m.L('c5', 5))
    m.put(m.boom(), m.L('c6', 0))
    m.put(m.crackle(3.0), m.L('c6', 3))
    m.put(m.whoosh(), m.L('c7', 0))
    m.put(m.boom(), m.L('c8', 0))
    m.put(m.ding(), m.L('c8', 5))
    m.put(m.whoosh(), m.L('outro', 0))
