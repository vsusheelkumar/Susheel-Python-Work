from collections import defaultdict

d = defaultdict(lambda: 0)

print(d['WRONG'])  # Returns 0 instead of KeyError like in regular dict