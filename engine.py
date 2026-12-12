def run(data):
    first, second = data['stock']
    cities = data['cities']
    demand = sum(row[0] for row in cities.values())
    if min(first,second) < 0 or any(row[0]<0 for row in cities.values()):
        raise ValueError('Negative quantities')
    if first + second < demand:
        return dict(summary='Insufficient stock', metrics={'Shortfall':demand-first-second},details={})
    # Every unit shifted from B to A saves cost_b - cost_a.
    ordered = sorted(cities, key=lambda city: cities[city][2]-cities[city][1], reverse=True)
    cost = 0
    plan = {}
    for city in ordered:
        qty, a, b = cities[city]
        from_a = min(first,qty) if a < b else max(0, qty-second)
        from_b = qty-from_a
        first -= from_a
        second -= from_b
        cost += a*from_a+b*from_b
        plan[city] = dict(A=from_a, B=from_b)
    return dict(summary=f'Minimum cost ${cost}',metrics={k:v[0] for k,v in cities.items()},details=plan)
