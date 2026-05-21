from database.neo4j.client import get_driver

d = get_driver()
s = d.session()

q1 = """
MATCH (a:ThreatActor)-[:USES]->(t:Tool)
WHERE toLower(a.name) CONTAINS 'putter panda'
RETURN a.name AS actor, collect(DISTINCT t.name) AS tools
"""

q2 = """
MATCH (t:Tool)<-[:USES]-(a:ThreatActor)
WHERE toLower(t.name) = '3para rat'
RETURN t.name AS tool, count(DISTINCT a) AS actor_count, collect(DISTINCT a.name)[0..20] AS actors
"""

q3 = """
MATCH (t:Tool)<-[:USES]-(a:ThreatActor)
RETURN t.name AS tool, count(DISTINCT a) AS actor_count
ORDER BY actor_count DESC
LIMIT 10
"""

print('APT2->tools:', s.run(q1).data())
print('3PARA usage:', s.run(q2).data())
print('Top tool connectivity:', s.run(q3).data())

s.close()
d.close()
