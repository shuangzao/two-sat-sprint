import gc
import sys
from os import listdir

gc.disable()
sys.setrecursionlimit(100000)

# Node id of literal lit is _LIT[lit + 2000]; its negation is node ^ 1,
# which is also _LIT[2000 - lit]. Variable v uses nodes 2v (true) and
# 2v + 1 (false).
_LIT = [lit + lit if lit > 0 else 1 - lit - lit for lit in range(-2000, 2001)]


class Unsat(Exception):
    pass


def solve(data):
    ints = list(map(int, data.split()))
    lit = _LIT
    pos = 1
    out = []
    for _ in range(ints[0]):
        n = ints[pos]
        m = ints[pos + 1]
        pos += 2
        end = pos + 2 * m
        size = 2 * n + 2
        if m > n:
            g = [[] for _ in range(size)]
            for i in range(pos, end, 2):
                a = ints[i]
                b = ints[i + 1]
                if a == -b:
                    continue
                g[lit[2000 - a]].append(lit[2000 + b])
                if a != b:
                    g[lit[2000 - b]].append(lit[2000 + a])
            starts = range(2, size)
        else:
            g = [None] * size
            starts = []
            for i in range(pos, end, 2):
                a = ints[i]
                b = ints[i + 1]
                if a == -b:
                    continue
                s = lit[2000 - a]
                lst = g[s]
                if lst is None:
                    lst = g[s] = []
                    starts.append(s)
                lst.append(lit[2000 + b])
                if a != b:
                    s = lit[2000 - b]
                    lst = g[s]
                    if lst is None:
                        lst = g[s] = []
                        starts.append(s)
                    lst.append(lit[2000 + a])
        pos = end
        # index[v]: 0 unvisited, >0 discovery order while on the stack,
        # negated once its component is closed.
        index = [0] * size
        low = [0] * size
        comp = [-1] * size
        stack = []
        counter = 1
        cid = 0

        def dfs(v, g=g, index=index, low=low, comp=comp,
                push=stack.append, pop=stack.pop):
            nonlocal counter, cid
            iv = counter
            counter += 1
            index[v] = iv
            lv = iv
            push(v)
            for w in g[v] or ():
                iw = index[w]
                if not iw:
                    dfs(w)
                    if low[w] < lv:
                        lv = low[w]
                elif iw > 0 and iw < lv:
                    lv = iw
            low[v] = lv
            if lv == iv:
                while True:
                    w = pop()
                    index[w] = -index[w]
                    comp[w] = cid
                    if comp[w ^ 1] == cid:
                        raise Unsat
                    if w == v:
                        break
                cid += 1

        try:
            for s in starts:
                if not index[s] and g[s]:
                    dfs(s)
            out.append(b"SAT")
        except Unsat:
            out.append(b"UNSAT")
    return b"\n".join(out) + b"\n"


def main():
    try:
        names = listdir("/input")
    except OSError:
        names = []
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        data = sys.stdin.buffer.read()
        out_path = None
    else:
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out_path = "/output/" + name[:-3] + ".out"
    # Tarjan recursion can follow a 4000-literal implication chain, so
    # solve on a thread with a large stack.
    result = []

    def run():
        try:
            result.append(solve(data))
        except BaseException as exc:  # re-raised on the main thread
            result.append(exc)

    import threading

    try:
        threading.stack_size(64 * 1024 * 1024)
    except (ValueError, RuntimeError):
        pass
    t = threading.Thread(target=run)
    t.start()
    t.join()
    if isinstance(result[0], BaseException):
        raise result[0]
    if out_path is None:
        sys.stdout.buffer.write(result[0])
    else:
        with open(out_path, "wb") as f:
            f.write(result[0])


if __name__ == "__main__":
    main()
