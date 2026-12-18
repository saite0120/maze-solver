import os, heapq
from array import array

def bidir(grid, R, C, s, e):
    N = R * C
    vf = bytearray(N); vb = bytearray(N)
    vf[s] = 1; vb[e] = 1
    ff = [s]; fb = [e]; df = db = 0; best = -1
    Cm1 = C - 1; NmC = N - C
    while ff and fb:
        if len(ff) <= len(fb):
            df += 1; nxt = []; ap = nxt.append; tot = df + db
            for pos in ff:
                c = pos % C
                if c:
                    q = pos - 1
                    if grid[q] != 35 and not vf[q]:
                        if vb[q] and (best < 0 or tot < best): best = tot
                        vf[q] = 1; ap(q)
                if c < Cm1:
                    q = pos + 1
                    if grid[q] != 35 and not vf[q]:
                        if vb[q] and (best < 0 or tot < best): best = tot
                        vf[q] = 1; ap(q)
                if pos >= C:
                    q = pos - C
                    if grid[q] != 35 and not vf[q]:
                        if vb[q] and (best < 0 or tot < best): best = tot
                        vf[q] = 1; ap(q)
                if pos < NmC:
                    q = pos + C
                    if grid[q] != 35 and not vf[q]:
                        if vb[q] and (best < 0 or tot < best): best = tot
                        vf[q] = 1; ap(q)
            ff = nxt
        else:
            db += 1; nxt = []; ap = nxt.append; tot = df + db
            for pos in fb:
                c = pos % C
                if c:
                    q = pos - 1
                    if grid[q] != 35 and not vb[q]:
                        if vf[q] and (best < 0 or tot < best): best = tot
                        vb[q] = 1; ap(q)
                if c < Cm1:
                    q = pos + 1
                    if grid[q] != 35 and not vb[q]:
                        if vf[q] and (best < 0 or tot < best): best = tot
                        vb[q] = 1; ap(q)
                if pos >= C:
                    q = pos - C
                    if grid[q] != 35 and not vb[q]:
                        if vf[q] and (best < 0 or tot < best): best = tot
                        vb[q] = 1; ap(q)
                if pos < NmC:
                    q = pos + C
                    if grid[q] != 35 and not vb[q]:
                        if vf[q] and (best < 0 or tot < best): best = tot
                        vb[q] = 1; ap(q)
            fb = nxt
        if best >= 0 and df + db >= best:
            return best
    return best

def astar(grid, R, C, s, e, cap):
    N = R * C
    er, ec = divmod(e, C); sr, sc = divmod(s, C)
    g = array('i', [-1]) * N; g[s] = 0
    heap = [(abs(sr - er) + abs(sc - ec), 0, s)]
    Cm1 = C - 1; Rm1 = R - 1; exp = 0
    push = heapq.heappush; pop = heapq.heappop
    while heap:
        f, negg, pos = pop(heap)
        gv = -negg
        if gv != g[pos]:
            continue
        if pos == e:
            return gv
        exp += 1
        if exp > cap:
            return None
        r, c = divmod(pos, C); ng = gv + 1
        if c:
            q = pos - 1
            if grid[q] != 35 and (g[q] < 0 or ng < g[q]):
                g[q] = ng; push(heap, (ng + abs(r - er) + abs(c - 1 - ec), -ng, q))
        if c < Cm1:
            q = pos + 1
            if grid[q] != 35 and (g[q] < 0 or ng < g[q]):
                g[q] = ng; push(heap, (ng + abs(r - er) + abs(c + 1 - ec), -ng, q))
        if r:
            q = pos - C
            if grid[q] != 35 and (g[q] < 0 or ng < g[q]):
                g[q] = ng; push(heap, (ng + abs(r - 1 - er) + abs(c - ec), -ng, q))
        if r < Rm1:
            q = pos + C
            if grid[q] != 35 and (g[q] < 0 or ng < g[q]):
                g[q] = ng; push(heap, (ng + abs(r + 1 - er) + abs(c - ec), -ng, q))
    return -1

def solve_block(rows):
    R = len(rows); C = len(rows[0])
    grid = b''.join(rows)
    s = grid.find(b'S'); e = grid.find(b'E')
    if s < 0 or e < 0:
        return -1
    if R * C <= 60000:
        return bidir(grid, R, C, s, e)
    ans = astar(grid, R, C, s, e, 250000)
    if ans is None:
        return bidir(grid, R, C, s, e)
    return ans

def main():
    name = None
    for f in os.listdir('/input'):
        if f.endswith('.in'):
            name = f; break
    if name is None:
        return
    with open('/input/' + name, 'rb') as fh:
        data = fh.read()
    out = []
    for block in data.split(b'\n\n'):
        if not block.strip():
            continue
        rows = [r.rstrip(b'\r') for r in block.rstrip(b'\n').split(b'\n')]
        out.append(str(solve_block(rows)))
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as fh:
        fh.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
