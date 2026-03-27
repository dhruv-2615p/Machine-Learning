import csv, math

def read_csv(fn):
    f = open(fn, 'r')
    txt = f.read().strip().split('\n')
    f.close()
    hdr = txt[0].split(',')
    rows = []
    for t in txt[1:]:
        rows.append(t.split(','))
    return hdr, rows

hdr, rows = read_csv("New York City Taxi Trip Duration.csv")
li = hdr.index("pickup_latitude")
lo = hdr.index("pickup_longitude")

pts = []
for r in rows:
    try:
        pts.append( (float(r[li]), float(r[lo])) )
    except:
        pass

def norm_col(vals):
    mn = min(vals)
    mx = max(vals)
    res = []
    for v in vals:
        if mx-mn==0:
            res.append(0)
        else:
            res.append((v-mn)/(mx-mn))
    return res

lats = [p[0] for p in pts]
lons = [p[1] for p in pts]
nlats = norm_col(lats)
nlons = norm_col(lons)
pnts = []
for i in range(len(nlats)):
    pnts.append( (nlats[i], nlons[i]) )

def ed(p, q):
    return math.sqrt((p[0]-q[0])**2 + (p[1]-q[1])**2)

eps = 0.03
minp = 5

def nbrs(i, pts, eps):
    ns = []
    for j, p in enumerate(pts):
        if ed(pts[i], p) <= eps:
            ns.append(j)
    return ns

def expand(i, ns, cid, pts, clust, vis):
    k = 0
    while k < len(ns):
        j = ns[k]
        if not vis[j]:
            vis[j] = True
            ns2 = nbrs(j, pts, eps)
            if len(ns2) >= minp:
                ns.extend(ns2)
        if clust[j] == 0:
            clust[j] = cid
        k += 1

def dbscan(pts, eps, minp):
    n = len(pts)
    cl = [0]*n
    vis = [False]*n
    cid = 0
    for i in range(n):
        if not vis[i]:
            vis[i] = True
            ns = nbrs(i, pts, eps)
            if len(ns) < minp:
                cl[i] = -1
            else:
                cid += 1
                cl[i] = cid
                expand(i, ns, cid, pts, cl, vis)
    return cl

clids = dbscan(pnts, eps, minp)

def sil_score(pts, cl):
    n = len(pts)
    s_vals = []
    for i in range(n):
        if cl[i]==-1:
            continue
        same = []
        for j in range(n):
            if cl[j]==cl[i] and j!=i:
                same.append(j)
        if same:
            a = 0
            for j in same:
                a += ed(pts[i], pts[j])
            a = a/len(same)
        else:
            a = 0

        b = float('inf')
        clset = set(cl)
        if -1 in clset: clset.remove(-1)
        for cid in clset:
            if cid==cl[i]:
                continue
            other = []
            for j in range(n):
                if cl[j]==cid:
                    other.append(j)
            if other:
                avg = 0
                for j in other:
                    avg += ed(pts[i], pts[j])
                avg = avg/len(other)
                if avg < b:
                    b = avg
        s = 0 if max(a,b)==0 else (b-a)/max(a,b)
        s_vals.append(s)
    if s_vals:
        return sum(s_vals)/len(s_vals)
    return 0

ovr = sil_score(pnts, clids)
print("Overall Silhouette Score:", round(ovr,4))

clset = sorted(set(clids) - set([-1]))
for cid in clset:
    idxs = []
    for i in range(len(pnts)):
        if clids[i]==cid:
            idxs.append(i)
    sils = []
    for i in idxs:
        same = [j for j in idxs if j!=i]
        if same:
            a = sum(ed(pnts[i], pnts[j]) for j in same)/len(same)
        else:
            a = 0
        b = float('inf')
        for other in clset:
            if other==cid: continue
            oidx = [j for j in range(len(pnts)) if clids[j]==other]
            if oidx:
                avg = sum(ed(pnts[i], pnts[j]) for j in oidx)/len(oidx)
                if avg < b: b = avg
        s = 0 if max(a,b)==0 else (b-a)/max(a,b)
        sils.append(s)
    print("Cluster", cid, "Count:", len(idxs), "Mean Silhouette:", round(sum(sils)/len(sils),4))