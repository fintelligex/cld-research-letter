"""Monte Carlo value of E[S_d], S_d = sqrt(T * mu' Sigma^-1 mu), for d zero-mean Gaussian factors, T = 250."""
import numpy as np
rng = np.random.default_rng(7)
T, draws = 250, 20000
for d in (2, 4, 8, 12):
    s = np.empty(draws)
    for i in range(draws):
        F = rng.standard_normal((T, d))
        mu = F.mean(0); S = np.cov(F.T)
        s[i] = np.sqrt(T * mu @ np.linalg.solve(S, mu))
    print(d, round(s.mean(), 3), "se", round(s.std() / np.sqrt(draws), 4))
