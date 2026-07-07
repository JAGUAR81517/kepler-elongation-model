import numpy as np


# =========================
# ORBIT CLASS
# =========================
class Orbit:
    def __init__(self, a, e, T, tau, Omega, i, omega):

        self.a = a
        self.e = e
        self.T = T
        self.tau = tau

        self.Omega = np.radians(Omega)
        self.i = np.radians(i)
        self.omega = np.radians(omega)


PLANETS = {
    "지구": {
        "a": 1.000,
        "e": 0.01677086,
        "T": 365.25641,
        "tau": 140.0,
        "Omega": 348.73936,
        "i": 0.00005,
        "omega": 114.20783
    },
    "수성": {
        "a": 0.38709893,
        "e": 0.20563069,
        "T": 87.96934,
        "tau": 0.0,
        "Omega": 48.33167,
        "i": 7.00487,
        "omega": 29.12478
    },
    "금성": {
        "a": 0.72333199,
        "e": 0.00677323,
        "T": 224.70069,
        "tau": 0.0,
        "Omega": 76.68069,
        "i": 3.39471,
        "omega": 54.85229
    }
}


def make_orbit(name):
    d = PLANETS[name]
    return Orbit(d["a"], d["e"], d["T"], d["tau"],
                 d["Omega"], d["i"], d["omega"])


# =========================
# KEPLER
# =========================
def mean_motion(o):
    return 2 * np.pi / o.T


def mean_anomaly(t, o):
    return mean_motion(o) * (t - o.tau)


def eccentric_anomaly(M, e, tol):
    E = M
    while True:
        f = E - e * np.sin(E) - M
        fp = 1 - e * np.cos(E)
        E_new = E - f / fp
        if abs(E_new - E) < tol:
            return E_new
        E = E_new


def true_anomaly(E, e):
    return np.mod(
        np.arctan2(
            np.sqrt(1 - e**2) * np.sin(E),
            np.cos(E) - e
        ),
        2*np.pi
    )


def radius(a, e, nu):
    return a * (1 - e**2) / (1 + e * np.cos(nu))


# =========================
# POSITION
# =========================
def rotation_matrix(Omega, i, omega):
    Rz_O = np.array([
        [np.cos(Omega), -np.sin(Omega), 0],
        [np.sin(Omega),  np.cos(Omega), 0],
        [0, 0, 1]
    ])

    Rx_i = np.array([
        [1, 0, 0],
        [0, np.cos(i), -np.sin(i)],
        [0, np.sin(i),  np.cos(i)]
    ])

    Rz_w = np.array([
        [np.cos(omega), -np.sin(omega), 0],
        [np.sin(omega),  np.cos(omega), 0],
        [0, 0, 1]
    ])

    return Rz_O @ Rx_i @ Rz_w


def position(r, nu, o):
    r_orb = np.array([
        r * np.cos(nu),
        r * np.sin(nu),
        0
    ])
    R = rotation_matrix(o.Omega, o.i, o.omega)
    return R @ r_orb


# =========================
# ELONGATION
# =========================
def elongation(rE, rP):

    # 🔥 안정적인 기준 벡터 정의
    v1 = -rE
    v2 = rP - rE

    denom = np.linalg.norm(v1) * np.linalg.norm(v2)
    cos_a = np.dot(v1, v2) / denom

    cos_a = np.clip(cos_a, -1.0, 1.0)

    return np.arccos(cos_a)


# =========================
# STATE
# =========================
def state(o, t, tol):
    M = mean_anomaly(t, o)
    E = eccentric_anomaly(M, o.e, tol)
    nu = true_anomaly(E, o.e)
    r = radius(o.a, o.e, nu)
    return position(r, nu, o)


def elongation_time(t, body1, body2, tol):
    r1 = state(body1, t, tol)
    r2 = state(body2, t, tol)
    return elongation(r1, r2)


# =========================
# 🔥 FINAL FIXED SEARCH
# =========================
def max_elongation(a, b, body1, body2, tol):

    def f(t):
        return elongation_time(t, body1, body2, tol)

    # 1) coarse scan
    N = 60000
    ts = np.linspace(a, b, N)
    vals = np.array([f(t) for t in ts])

    idx = np.argmax(vals)
    t_peak = ts[idx]

    # 2) local refine window
    span = (b - a) * 0.005

    a2 = max(a, t_peak - span)
    b2 = min(b, t_peak + span)

    ts2 = np.linspace(a2, b2, N)
    vals2 = np.array([f(t) for t in ts2])

    idx2 = np.argmax(vals2)

    return ts2[idx2], vals2[idx2]


# =========================
# MAIN
# =========================
print(list(PLANETS.keys()))

body1 = make_orbit(input("지구: "))
body2 = make_orbit(input("행성: "))

t1 = float(input("start t: "))
t2 = float(input("end t: "))

m = int(input("NR tol 10^-m: "))
tol = 10 ** (-m)

t_max, alpha_max = max_elongation(t1, t2, body1, body2, tol)

print("\nRESULT")
print("t_max =", t_max)
print("alpha_max =", np.degrees(alpha_max), "deg")