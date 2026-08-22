import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Given
true_mu = 800
true_var = 100

np.random.seed(42)
y = np.random.normal(loc=true_mu, scale=np.sqrt(true_var), size=500)

plt.hist(y, bins=30)
plt.title("Generated Data")
plt.show()

def gradient(mu, sigma, y, n, m, s, a, b):
    grad_mu = ((n * mu - np.sum(y)) / (sigma**2)) + ((mu - m) / (s**2))
    grad_sigma = (
        (n / sigma)
        - (np.sum((y - mu)**2) / (sigma**3))
        + ((sigma - a) / (b**2))
    )
    return np.array([grad_mu, grad_sigma])

def V(mu, sigma, y, n, m, s, a, b):
    log_likelihood = np.sum(norm.logpdf(y, mu, sigma))
    log_prior = norm.logpdf(mu, m, s) + norm.logpdf(sigma, a, b)
    return -(log_likelihood + log_prior)  # negative log posterior

def HMC(y, n, m, s, a, b, step, L, initial_q, nsamp, nburn):
    mu_chain = np.zeros(nsamp)
    sigma_chain = np.zeros(nsamp)
    mu_chain[0] = initial_q[0]
    sigma_chain[0] = initial_q[1]
    
    reject = 0
    i = 0
    while i < nsamp - 1:
        q = np.array([mu_chain[i], sigma_chain[i]])
        p = np.random.normal(0, 1, size=2)
        
        current_q = q.copy()
        current_p = p.copy()
        current_V = V(q[0], q[1], y, n, m, s, a, b)
        current_T = np.sum(current_p**2) / 2
        
        # Leapfrog steps
        for _ in range(L):
            p -= (step / 2) * gradient(q[0], q[1], y, n, m, s, a, b)
            q += step * p
            p -= (step / 2) * gradient(q[0], q[1], y, n, m, s, a, b)
            
        proposed_q = q
        proposed_p = p
        proposed_V = V(proposed_q[0], proposed_q[1], y, n, m, s, a, b)
        proposed_T = np.sum(proposed_p**2) / 2
        
        accept_prob = min(1, np.exp(current_V + current_T - proposed_V - proposed_T))
        
        if np.random.rand() < accept_prob and proposed_q[1] > 0:
            mu_chain[i+1] = proposed_q[0]
            sigma_chain[i+1] = proposed_q[1]
        else:
            mu_chain[i+1] = mu_chain[i]
            sigma_chain[i+1] = sigma_chain[i]
            reject += 1
        i += 1
        
    # Remove burn-in
    mu_post = mu_chain[nburn:]
    sigma_post = sigma_chain[nburn:]
    
    return mu_post, sigma_post, reject

# Run HMC
mu_post, sigma_post, reject = HMC(
    y=y,
    n=len(y),
    m=1000, s=20,
    a=10, b=2,
    step=0.02,
    L=12,
    initial_q=[1000, 11],
    nsamp=6000,
    nburn=2000
)

print("Rejections:", reject)

# Plot Results
plt.figure(figsize=(12,4))
plt.subplot(1,2,1)
plt.hist(mu_post, bins=50, density=True)
plt.axvline(np.mean(mu_post), linestyle='--', label="Mean", color="red")
plt.axvline(800, linestyle=':', label="True mu = 800", color="black")
plt.title("Posterior Distribution of mu")
plt.xlabel("mu")
plt.legend()

plt.subplot(1,2,2)
plt.hist(sigma_post, bins=50, density=True)
plt.axvline(np.mean(sigma_post), linestyle='--', label="Mean", color="red")
plt.axvline(10, linestyle=':', label="True sigma = 10", color="black")
plt.title("Posterior Distribution of sigma")
plt.xlabel("sigma")
plt.ylabel("Density")
plt.legend()
plt.show()
