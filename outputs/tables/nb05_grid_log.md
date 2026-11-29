# Tuning grid log: inner-holdout PR-AUC per configuration

| Fold | Model | Configuration | Inner PR-AUC | Chosen |
|---|---|---|---|---|
| F1 | LR | C 0.01 | 0.7369 |  |
| F1 | LR | C 0.1 | 0.7370 | chosen |
| F1 | LR | C 1.0 | 0.7370 |  |
| F1 | LR | C 10.0 | 0.7370 |  |
| F1 | Random Forest | depth None, leaf 1 | 0.7253 |  |
| F1 | Random Forest | depth None, leaf 5 | 0.7274 |  |
| F1 | Random Forest | depth None, leaf 20 | 0.7278 |  |
| F1 | Random Forest | depth 10, leaf 1 | 0.7173 |  |
| F1 | Random Forest | depth 10, leaf 5 | 0.7243 |  |
| F1 | Random Forest | depth 10, leaf 20 | 0.7266 |  |
| F1 | Random Forest | depth 20, leaf 1 | 0.7223 |  |
| F1 | Random Forest | depth 20, leaf 5 | 0.7283 | chosen |
| F1 | Random Forest | depth 20, leaf 20 | 0.7278 |  |
| F1 | XGBoost | lr 0.05, depth 3, trees 301 | 0.7332 |  |
| F1 | XGBoost | lr 0.05, depth 6, trees 122 | 0.7280 |  |
| F1 | XGBoost | lr 0.1, depth 3, trees 156 | 0.7334 | chosen |
| F1 | XGBoost | lr 0.1, depth 6, trees 35 | 0.7273 |  |
| F1 | LightGBM | lr 0.05, leaves 31, trees 19 | 0.7128 |  |
| F1 | LightGBM | lr 0.05, leaves 63, trees 20 | 0.7146 | chosen |
| F1 | LightGBM | lr 0.1, leaves 31, trees 9 | 0.7101 |  |
| F1 | LightGBM | lr 0.1, leaves 63, trees 10 | 0.7112 |  |
| F2 | LR | C 0.01 | 0.7232 |  |
| F2 | LR | C 0.1 | 0.7244 |  |
| F2 | LR | C 1.0 | 0.7244 |  |
| F2 | LR | C 10.0 | 0.7245 | chosen |
| F2 | Random Forest | depth None, leaf 1 | 0.6966 |  |
| F2 | Random Forest | depth None, leaf 5 | 0.6900 |  |
| F2 | Random Forest | depth None, leaf 20 | 0.6736 |  |
| F2 | Random Forest | depth 10, leaf 1 | 0.6767 |  |
| F2 | Random Forest | depth 10, leaf 5 | 0.6766 |  |
| F2 | Random Forest | depth 10, leaf 20 | 0.6697 |  |
| F2 | Random Forest | depth 20, leaf 1 | 0.6970 | chosen |
| F2 | Random Forest | depth 20, leaf 5 | 0.6906 |  |
| F2 | Random Forest | depth 20, leaf 20 | 0.6736 |  |
| F2 | XGBoost | lr 0.05, depth 3, trees 235 | 0.7176 | chosen |
| F2 | XGBoost | lr 0.05, depth 6, trees 147 | 0.7130 |  |
| F2 | XGBoost | lr 0.1, depth 3, trees 76 | 0.7160 |  |
| F2 | XGBoost | lr 0.1, depth 6, trees 73 | 0.7129 |  |
| F2 | LightGBM | lr 0.05, leaves 31, trees 9 | 0.6249 |  |
| F2 | LightGBM | lr 0.05, leaves 63, trees 9 | 0.6404 | chosen |
| F2 | LightGBM | lr 0.1, leaves 31, trees 4 | 0.6206 |  |
| F2 | LightGBM | lr 0.1, leaves 63, trees 4 | 0.6138 |  |
| F3 | LR | C 0.01 | 0.7214 |  |
| F3 | LR | C 0.1 | 0.7218 |  |
| F3 | LR | C 1.0 | 0.7219 |  |
| F3 | LR | C 10.0 | 0.7219 | chosen |
| F3 | Random Forest | depth None, leaf 1 | 0.6962 |  |
| F3 | Random Forest | depth None, leaf 5 | 0.7325 |  |
| F3 | Random Forest | depth None, leaf 20 | 0.7279 |  |
| F3 | Random Forest | depth 10, leaf 1 | 0.7229 |  |
| F3 | Random Forest | depth 10, leaf 5 | 0.7238 |  |
| F3 | Random Forest | depth 10, leaf 20 | 0.7214 |  |
| F3 | Random Forest | depth 20, leaf 1 | 0.7169 |  |
| F3 | Random Forest | depth 20, leaf 5 | 0.7338 | chosen |
| F3 | Random Forest | depth 20, leaf 20 | 0.7279 |  |
| F3 | XGBoost | lr 0.05, depth 3, trees 124 | 0.7238 |  |
| F3 | XGBoost | lr 0.05, depth 6, trees 122 | 0.7298 | chosen |
| F3 | XGBoost | lr 0.1, depth 3, trees 76 | 0.7233 |  |
| F3 | XGBoost | lr 0.1, depth 6, trees 85 | 0.7297 |  |
| F3 | LightGBM | lr 0.05, leaves 31, trees 16 | 0.7129 | chosen |
| F3 | LightGBM | lr 0.05, leaves 63, trees 17 | 0.7121 |  |
| F3 | LightGBM | lr 0.1, leaves 31, trees 7 | 0.7046 |  |
| F3 | LightGBM | lr 0.1, leaves 63, trees 8 | 0.7080 |  |
| F4 | LR | C 0.01 | 0.7308 | chosen |
| F4 | LR | C 0.1 | 0.7306 |  |
| F4 | LR | C 1.0 | 0.7306 |  |
| F4 | LR | C 10.0 | 0.7306 |  |
| F4 | Random Forest | depth None, leaf 1 | 0.7041 |  |
| F4 | Random Forest | depth None, leaf 5 | 0.7350 |  |
| F4 | Random Forest | depth None, leaf 20 | 0.7284 |  |
| F4 | Random Forest | depth 10, leaf 1 | 0.7241 |  |
| F4 | Random Forest | depth 10, leaf 5 | 0.7225 |  |
| F4 | Random Forest | depth 10, leaf 20 | 0.7192 |  |
| F4 | Random Forest | depth 20, leaf 1 | 0.7206 |  |
| F4 | Random Forest | depth 20, leaf 5 | 0.7358 | chosen |
| F4 | Random Forest | depth 20, leaf 20 | 0.7281 |  |
| F4 | XGBoost | lr 0.05, depth 3, trees 155 | 0.7328 |  |
| F4 | XGBoost | lr 0.05, depth 6, trees 15 | 0.7280 |  |
| F4 | XGBoost | lr 0.1, depth 3, trees 75 | 0.7329 | chosen |
| F4 | XGBoost | lr 0.1, depth 6, trees 25 | 0.7300 |  |
| F4 | LightGBM | lr 0.05, leaves 31, trees 11 | 0.7053 |  |
| F4 | LightGBM | lr 0.05, leaves 63, trees 12 | 0.7083 | chosen |
| F4 | LightGBM | lr 0.1, leaves 31, trees 5 | 0.6985 |  |
| F4 | LightGBM | lr 0.1, leaves 63, trees 5 | 0.7002 |  |
