# FILE: sfx.py
MUSIC = "history"

def cues(m):
    m.put(m.whoosh(), 0.05)
    m.put(m.boom(), m.L('intro', 1))
    m.put(m.whoosh(), m.L('c1', 0))
    m.put(m.ding(), m.L('c1', 4))
    m.put(m.boom(), m.L('c2', 0))
    m.put(m.ding(), m.L('c2', 5))
    m.put(m.whoosh(), m.L('c3', 0))
    m.put(m.boom(), m.L('c3', 3))
    m.put(m.ding(), m.L('c4', 2))
    m.put(m.boom(), m.L('c4', 7))
    m.put(m.whoosh(), m.L('c5', 0))
    m.put(m.ding(), m.L('c5', 4))
    m.put(m.boom(), m.L('c6', 0))
    m.put(m.ding(), m.L('c6', 6))
    m.put(m.whoosh(), m.L('c7', 0))
    m.put(m.boom(), m.L('c7', 5))
    m.put(m.ding(), m.L('outro', 0))
    m.put(m.whoosh(), m.L('outro', 1))
