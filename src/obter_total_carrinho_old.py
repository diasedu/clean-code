def proc(p, c):
    if p != None:
        if len(p) > 0:
            t = 0
            for i in range(len(p)):
                if p[i]["q"] > 0:
                    t = t + p[i]["pr"] * p[i]["q"]
            if c == "vip": d = t * 0.15
            elif c == "reg": d = t * 0.05
            else: d = 0
            t = t - d
            f = 0 if t >= 200 else 25
            t = t + f
            print("Total: R$ " + str(round(t, 2)) + " (desconto: R$ " + str(round(d, 2)) + ", frete: R$ " + str(f) + ")")
            return t
        else:
            print("erro")
            return None
    else:
        print("erro")
        return None


itens = [
    {"n": "Teclado", "pr": 120.0, "q": 1},
    {"n": "Mouse", "pr": 50.0, "q": 2},
    {"n": "Cabo", "pr": 15.0, "q": 0},
]

proc(itens, "novo")