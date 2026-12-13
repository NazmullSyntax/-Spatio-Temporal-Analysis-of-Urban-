import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, torch, torch.nn as nn, torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
from sklearn.neighbors import NearestNeighbors
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from xgboost import XGBRegressor
from scipy.stats import wilcoxon

df = pd.read_csv('01_data/master/dhaka_green_space_master.csv').dropna(subset=['NDVI','NDBI','LST','LST_Night','Population']).copy()
out = []
for _, g in df.groupby('Year'):
    sub = g.copy()
    coords = np.radians(sub[['lat','lon']].to_numpy())
    idx = NearestNeighbors(n_neighbors=9, metric='haversine').fit(coords).kneighbors(coords, return_distance=False)[:, 1:]
    sub['NDVI_nbr'] = sub['NDVI'].to_numpy()[idx].mean(axis=1)
    sub['NDBI_nbr'] = sub['NDBI'].to_numpy()[idx].mean(axis=1)
    out.append(sub)
d = pd.concat(out, ignore_index=True)
c7 = ['NDVI','NDBI','LST_Night','Population','Year','NDVI_nbr','NDBI_nbr']
c5 = c7[:5]

def eval_sttn(cols, bn=False, h=(64,32,16), lr=0.005, wd=0.0, seed=42):
    torch.manual_seed(seed); np.random.seed(seed)
    X, y = d[cols].to_numpy(np.float32), d['LST'].to_numpy(np.float32)
    groups = pd.cut(d['lat'], bins=5, labels=False).to_numpy()
    r2s, maes, rmses, errs = [], [], [], []
    for tr, te in GroupKFold(5).split(X, y, groups):
        sc = StandardScaler()
        ld = DataLoader(TensorDataset(torch.tensor(sc.fit_transform(X[tr])), torch.tensor(y[tr]).view(-1,1)), batch_size=128, shuffle=True)
        layers = [nn.Linear(len(cols), h[0])] + ([nn.BatchNorm1d(h[0])] if bn else []) + [nn.ReLU(), nn.Dropout(0.1),
                  nn.Linear(h[0], h[1])] + ([nn.BatchNorm1d(h[1])] if bn else []) + [nn.ReLU(), nn.Dropout(0.1),
                  nn.Linear(h[1], h[2]), nn.ReLU(), nn.Linear(h[2], 1)]
        m = nn.Sequential(*layers)
        opt = optim.Adam(m.parameters(), lr=lr, weight_decay=wd)
        crit = nn.MSELoss()
        for _ in range(35):
            for bx, by in ld:
                opt.zero_grad(); crit(m(bx), by).backward(); opt.step()
        m.eval()
        with torch.no_grad(): p = m(torch.tensor(sc.transform(X[te]))).numpy().flatten()
        r2s.append(r2_score(y[te], p)); maes.append(mean_absolute_error(y[te], p))
        rmses.append(np.sqrt(mean_squared_error(y[te], p))); errs.extend(np.abs(y[te] - p))
    return np.mean(r2s), np.std(r2s), np.mean(maes), np.mean(rmses), np.array(errs)

print("=== 1. ABLATION & HYPERPARAMETER TUNING (Spatial 5-Fold) ===", flush=True)
r_full, s_full, m_full, rm_full, e_full = eval_sttn(c7)
print(f"STTN Full (Geo-Nbr, No BN)   : R2={r_full:.4f} (+/-{s_full:.4f}), MAE={m_full:.4f}, RMSE={rm_full:.4f}", flush=True)
r_nonbr, s_nonbr, m_nonbr, rm_nonbr, e_nonbr = eval_sttn(c5)
print(f"STTN Ablation (No Geo-Nbr)   : R2={r_nonbr:.4f} (+/-{s_nonbr:.4f}), MAE={m_nonbr:.4f}, RMSE={rm_nonbr:.4f}", flush=True)
r_bn, s_bn, m_bn, rm_bn, _ = eval_sttn(c7, bn=True)
print(f"STTN Ablation (With BN)      : R2={r_bn:.4f} (+/-{s_bn:.4f}), MAE={m_bn:.4f}, RMSE={rm_bn:.4f}", flush=True)
r_opt, s_opt, m_opt, rm_opt, _ = eval_sttn(c7, bn=False, h=(128,64,32), lr=0.002, wd=1e-4)
print(f"STTN Tuned (128-64-32, 2e-3) : R2={r_opt:.4f} (+/-{s_opt:.4f}), MAE={m_opt:.4f}, RMSE={rm_opt:.4f}", flush=True)

print("\n=== 2. STATISTICAL SIGNIFICANCE & ROBUSTNESS ===", flush=True)
print(f"Wilcoxon p-value (Geo-Nbr vs No-Nbr): {wilcoxon(e_full, e_nonbr)[1]:.4e}", flush=True)
seeds = [eval_sttn(c7, seed=s)[0] for s in [42, 7, 123]]
print(f"Multi-seed Spatial R2 (42, 7, 123) : {[round(x,4) for x in seeds]} | Mean={np.mean(seeds):.4f} (+/-{np.std(seeds):.4f})", flush=True)

print("\n=== 3. TEMPORAL VALIDATION (Train 2000-2020 -> Test 2025) ===", flush=True)
tr_m, te_m = (d['Year'] < 2025).to_numpy(), (d['Year'] == 2025).to_numpy()
X_a, y_a = d[c7].to_numpy(np.float32), d['LST'].to_numpy(np.float32)
for nm, md in [('RF', RandomForestRegressor(100, random_state=42)), ('GB', GradientBoostingRegressor(n_estimators=100, random_state=42)), ('XGB', XGBRegressor(n_estimators=100, random_state=42))]:
    pt = md.fit(X_a[tr_m], y_a[tr_m]).predict(X_a[te_m])
    print(f"{nm:4s} -> Temporal MAE={mean_absolute_error(y_a[te_m], pt):.4f}, RMSE={np.sqrt(mean_squared_error(y_a[te_m], pt)):.4f}, R2={r2_score(y_a[te_m], pt):.4f}", flush=True)
